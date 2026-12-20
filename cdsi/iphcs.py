"""M2 — 物理储备池评测：动力学驱动、IPC 谱、非线性阶数、负对照。

**设计决策**
1. M1 硬截断 tension-only（max(0, EA·ε)）用于静态 rank/波速基准（已回归测试）。
2. M2 动力学储备池用 **soft tension-only**：T = EA·ε · σ(s·ε)，其中 σ 是 sigmoid，
   s=20 让过渡区约 ±0.05 应变——数值上处处可导，Newton 稳定收敛。
3. 工作点扫描通过 **预应变 ε_pre** 和 **外力幅值 α** 两个参数：
   - 强预张（ε_pre ≥ 0.05）+ 小外力：所有索段始终紧张 → 近线性响应
   - 弱预张（ε_pre ≤ 0.02）+ 中到外力：活动集频繁切换 → 强非线性、历史依赖
4. 负对照：**纯线性系统**（K = BᵀWB，不取 tension-only），同一管线喂入。

符号契约见 docs/M1_SYMBOL_CONTRACT.md；输入/读出协议本模块内定义（对齐 ReservoirPy memory_capacity）。
"""
from __future__ import annotations
import numpy as np
from scipy.sparse.linalg import spsolve
from scipy.sparse import eye
from dataclasses import dataclass
from typing import Callable

from .mechanics import (
    BarNet, compatibility_matrix, material_stiffness,
    unit_vectors, square_lattice_net, tensions_and_forces,
)

# ══════════════════════════════════════════════════════════════════════════════
# 1. Soft tension-only 力学组件（M2 专用）
# ══════════════════════════════════════════════════════════════════════════════

def _sigmoid(z: np.ndarray) -> np.ndarray:
    """稳定 sigmoid。"""
    return np.where(z >= 0, 1.0 / (1.0 + np.exp(-z)),
                    np.exp(z) / (1.0 + np.exp(z)))

def soft_tension(net: BarNet, nodes: np.ndarray, steepness: float = 20.0,
                 eps_min: float = 1e-12) -> tuple[np.ndarray, np.ndarray]:
    """Soft tension-only：T = EA·ε · sigmoid(s·ε)。
    
    steepness 控制过渡陡度（sigmoid 宽度约 2/s）：
      s=20 → 过渡区约 ±0.1 ε，类似硬截断
      s=10 → 过渡区 ±0.2 ε，更平滑
    返回 (T, f_vec)：每段张力 + 节点力向量（同 tensions_and_forces 输出形状）。
    """
    ℓ = np.linalg.norm(nodes[net.edges[:, 1]] - nodes[net.edges[:, 0]], axis=1)
    if net.periodic:
        dx = nodes[net.edges[:, 1]] - nodes[net.edges[:, 0]]
        if net.Lx > 0:
            dx[:, 0] = np.where(dx[:, 0] > net.Lx/2, dx[:, 0] - net.Lx,
                                np.where(dx[:, 0] < -net.Lx/2, dx[:, 0] + net.Lx, dx[:, 0]))
        if net.Ly > 0:
            dx[:, 1] = np.where(dx[:, 1] > net.Ly/2, dx[:, 1] - net.Ly,
                                np.where(dx[:, 1] < -net.Ly/2, dx[:, 1] + net.Ly, dx[:, 1]))
        ℓ = np.linalg.norm(dx, axis=1)
    strain = (ℓ - net.lengths0) / np.maximum(net.lengths0, eps_min)
    # sigmoid gate → T 处处正，但小应变时很小
    gate = _sigmoid(steepness * strain)
    T = net.EA * strain * gate
    q = unit_vectors(net, nodes=nodes)
    f_vec = np.zeros(net.d * net.N)
    for e in range(net.E):
        i, j = net.edges[e]
        f_vec[net.d*i : net.d*(i+1)] -= T[e] * q[e]
        f_vec[net.d*j : net.d*(j+1)] += T[e] * q[e]
    return T, f_vec

def soft_total_stiffness(net: BarNet, nodes: np.ndarray, steepness: float = 20.0) -> np.ndarray:
    """K_total（soft tension-only）= K_m + K_σ。返回 dense 矩阵（2D N 较小时足够）。"""
    B = compatibility_matrix(net).toarray()
    W = np.diag(net.EA / np.maximum(net.lengths0, 1e-30))
    Km = B.T @ W @ B  # dense

    T, _ = soft_tension(net, nodes, steepness)
    ℓ = np.linalg.norm(nodes[net.edges[:, 1]] - nodes[net.edges[:, 0]], axis=1)
    ℓ_safe = np.maximum(ℓ, 1e-30)
    q = unit_vectors(net, nodes=nodes)
    d, N, E = net.d, net.N, net.E
    dN = d * N
    Ks = np.zeros((dN, dN))
    for e in range(E):
        if T[e] < 1e-15:
            continue
        i, j = net.edges[e]
        w = T[e] / ℓ_safe[e]
        qi = q[e]
        Ks[d*i:d*(i+1), d*i:d*(i+1)] += w * np.outer(qi, qi)
        Ks[d*j:d*(j+1), d*j:d*(j+1)] += w * np.outer(qi, qi)
        Ks[d*i:d*(i+1), d*j:d*(j+1)] -= w * np.outer(qi, qi)
        Ks[d*j:d*(j+1), d*i:d*(i+1)] -= w * np.outer(qi, qi)
    return Km + Ks

# ══════════════════════════════════════════════════════════════════════════════
# 2. 非线性静态求解器（soft Newton）
# ══════════════════════════════════════════════════════════════════════════════

@dataclass
class SoftSolveResult:
    nodes: np.ndarray
    tensions: np.ndarray
    forces: np.ndarray
    residual_norm: float
    n_iterations: int
    converged: bool

def solve_static_soft(net: BarNet, f_ext: np.ndarray | None = None,
                      fixed_nodes: np.ndarray | None = None,
                      max_iter: int = 300, tol_force: float = 1e-6,
                      tol_disp: float = 1e-6,
                      steepness: float = 20.0,
                      K_reg: float = 1e-4,
                      u0: np.ndarray | None = None,
                      incremental_steps: int = 20,
                      use_line_search: bool = True) -> SoftSolveResult:
    """Soft Newton-Raphson with full M1-style stabilization.
    
    Soft tension-only 虽然处处可导，但在零应变附近 K 条件数差 → 必须配：
    - 增量加载（强制 f_ext 渐变）
    - 线搜索（强制小步长）
    - 强 K_reg 正则化（默认 1e-4 比 M1 的 1e-10 大 6 个数量级）
    - 初值 u0 必须是正确的预张平衡态（不要给 zeros）
    """
    dN = net.d * net.N
    if f_ext is None:
        f_ext = np.zeros(dN)
    else:
        f_ext = np.asarray(f_ext, float).ravel()
    if u0 is None:
        u = np.zeros(dN)
    else:
        u = np.asarray(u0, float).ravel().copy()

    free_mask = np.ones(dN, dtype=bool)
    if fixed_nodes is not None:
        for i in fixed_nodes:
            free_mask[net.d*i : net.d*(i+1)] = False
    N_free = int(free_mask.sum())

    total_iters = 0
    total_R = None

    converged = False
    for inc in range(1, incremental_steps + 1):
        f_ext_inc = f_ext * inc / incremental_steps
        inc_converged = False
        for it_local in range(max_iter):
            nodes = (net.nodes + u.reshape(net.N, net.d))
            T, forces = soft_tension(net, nodes, steepness)
            R = f_ext_inc - forces
            R_free = R[free_mask]
            R_norm = np.linalg.norm(R_free)
            K = soft_total_stiffness(net, nodes, steepness)
            K_ff = K[free_mask][:, free_mask]
            if K_reg > 0:
                K_ff = K_ff + K_reg * np.eye(N_free)

            du = np.zeros(dN)
            try:
                du[free_mask] = np.linalg.solve(K_ff, R_free)
            except np.linalg.LinAlgError:
                du[free_mask] = np.linalg.lstsq(K_ff, R_free, rcond=None)[0]
            du_norm = np.linalg.norm(du)

            if R_norm < tol_force:
                inc_converged = True
                break

            if use_line_search and du_norm > 1e-15:
                # 线搜索：减半直到 R_norm 下降
                alpha = 1.0
                best_alpha = 0.0
                best_R = R_norm
                while alpha >= 1e-6:
                    u_try = u + alpha * du
                    nodes_try = (net.nodes + u_try.reshape(net.N, net.d))
                    _, f_try = soft_tension(net, nodes_try, steepness)
                    R_try = np.linalg.norm((f_ext_inc - f_try)[free_mask])
                    if R_try < best_R:
                        best_R, best_alpha = R_try, alpha
                        if R_try < R_norm:
                            break
                    alpha *= 0.5
                if best_alpha > 0:
                    u = u + best_alpha * du
                else:
                    u = u + 0.01 * du
            else:
                u = u + du

            total_iters += 1
            if total_iters > 2000:
                break
        total_R = R
        # 内层收敛后跳出外层
        if inc_converged:
            converged = True
            break
    if not converged:
        nodes_final = (net.nodes + u.reshape(net.N, net.d))
        T_final, forces_final = soft_tension(net, nodes_final, steepness)
        R_final_free = (f_ext - forces_final)[free_mask]
        return SoftSolveResult(
            nodes=nodes_final, tensions=T_final, forces=forces_final,
            residual_norm=float(np.linalg.norm(R_final_free)),
            n_iterations=total_iters, converged=False)

    nodes_final = (net.nodes + u.reshape(net.N, net.d))
    T_final, forces_final = soft_tension(net, nodes_final, steepness)
    R_final_free = (f_ext - forces_final)[free_mask]
    return SoftSolveResult(
        nodes=nodes_final, tensions=T_final, forces=forces_final,
        residual_norm=float(np.linalg.norm(R_final_free)),
        n_iterations=total_iters, converged=True)


# ══════════════════════════════════════════════════════════════════════════════
# 3. 储备池宿主构建 + 输入信号 + 节点映射
# ══════════════════════════════════════════════════════════════════════════════

def _docx_lattice_net(L: int, kind: str = "tri", periodic: bool = True,
                      prestrain: float = 0.02, spacing: float = 1.0) -> BarNet:
    """按 DOCX verify_fractal_net.build_lattice 的边定义构建。
    
    关键：DOCX 三角格的边 = 水平 + 竖直 + 对角线（(i+1, y+1)），
    和 generic_triangle_net（右上 + 右下 60°）布局不同。DOCX 三角格 +
    periodic + 固定节点消零模态后，M1 硬截断 solve_static 能正确收敛
    到均匀预张态（这是 M2 储备池稳定的前提）。
    """
    xs, ys = np.meshgrid(np.arange(L) * spacing, np.arange(L) * spacing, indexing="ij")
    nodes = np.stack([xs.ravel(), ys.ravel()], axis=1).astype(float)
    def idx(x, y):
        return ((x % L) * L + (y % L)) if periodic else (x * L + y)

    bonds = []
    if kind == "square":
        for x in range(L):
            for y in range(L):
                if periodic:
                    bonds.append((idx(x, y), idx(x+1, y)))
                    bonds.append((idx(x, y), idx(x, y+1)))
                else:
                    if x+1 < L: bonds.append((idx(x, y), idx(x+1, y)))
                    if y+1 < L: bonds.append((idx(x, y), idx(x, y+1)))
    elif kind == "tri":
        for x in range(L):
            for y in range(L):
                if periodic:
                    bonds.append((idx(x, y), idx(x+1, y)))
                    bonds.append((idx(x, y), idx(x, y+1)))
                    bonds.append((idx(x, y), idx(x+1, y+1)))
                else:
                    if x+1 < L: bonds.append((idx(x, y), idx(x+1, y)))
                    if y+1 < L: bonds.append((idx(x, y), idx(x, y+1)))
                    if x+1 < L and y+1 < L:
                        bonds.append((idx(x, y), idx(x+1, y+1)))
    else:
        raise ValueError(f"kind must be 'square' or 'tri', got {kind}")

    edges = np.asarray(bonds, dtype=int)
    p0 = nodes[edges[:, 0]]; p1 = nodes[edges[:, 1]]
    dx = p1 - p0
    Lx_val = Ly_val = L * spacing if periodic else 0.0
    if periodic:
        dx = dx - L * spacing * np.round(dx / (L * spacing))
    ℓ_node = np.linalg.norm(dx, axis=1)
    ℓ0 = ℓ_node / (1.0 + prestrain)
    return BarNet(nodes=nodes, edges=edges, lengths0=ℓ0,
                  EA=np.ones(len(edges)), tension_only=True,
                  periodic=periodic, Lx=Lx_val, Ly=Ly_val)


def make_bar_net(L: int, kind: str = "tri", periodic: bool = True,
                 prestrain: float = 0.02, spacing: float = 1.0) -> BarNet:
    """构建宿主 BarNet（默认 DOCX 三角格 + periodic）。
    
    prestrain > 0：ℓ0 = ℓ_node / (1+ε) → u=0 时所有索段 T=EA·ε 正预张。
    推荐 kind="tri"（DOCX 三角格），它 periodic + fixed=[0] 后能稳定收敛
    到均匀预张态 — 这是 M2 动力学的前提。
    
    宿主格子必须用 _docx_lattice_net 而非 generic_triangle_net，因为：
    - generic_triangle_net 的节点坐标是 60° 三角布局，MIC 和 DOCX 不一致
    - DOCX 三角格 + fixed_nodes=[0] → M1 solve_static iters=0 直接满足平衡
    """
    return _docx_lattice_net(L=L, kind=kind, periodic=periodic,
                             prestrain=prestrain, spacing=spacing)


def build_drive_mapping(net: BarNet, driver_nodes: list[int],
                        alpha: float = 0.1, dir: str = "y") -> Callable:
    """返回一个函数 u(t) → f_ext(t)：标量输入映射到节点载荷向量。
    
    f_ext[2*i + dim] = alpha * u(t) 对每个 driver node。
    alpha 是整体力标度因子（N per unit input）。
    """
    dim = 0 if dir == "x" else 1  # 默认 y 方向
    f_ext_template = np.zeros(net.d * net.N)
    for i in driver_nodes:
        f_ext_template[net.d * i + dim] = alpha

    def mapping(u_val: float) -> np.ndarray:
        return f_ext_template * u_val

    return mapping


def uniform_input_sequence(n_steps: int, low: float = -0.8, high: float = 0.8,
                           seed: int = 0) -> np.ndarray:
    """i.i.d. uniform [-0.8, 0.8] 输入序列，对齐 ReservoirPy memory_capacity。"""
    rng = np.random.default_rng(seed)
    return rng.uniform(low, high, n_steps)


# ══════════════════════════════════════════════════════════════════════════════
# 4. 动力学驱动管线（核心）
# ══════════════════════════════════════════════════════════════════════════════

@dataclass
class DriveConfig:
    u0_smoothing: float = 0.1  # 前向欧拉惯性：u_prev = (1-β)*u_prev + β*u_new (记忆)
    steepness: float = 20.0
    K_reg: float = 1e-8
    max_iter: int = 200
    tol_force: float = 1e-6

def _initial_prestress_state(net: BarNet, fixed_nodes: np.ndarray | None,
                             steepness: float = 20.0) -> tuple[np.ndarray, list[int]]:
    """先 hard 后 soft 两步走：
    1. hard solve_static（M1）找正确的活动集（全部索段活跃，T 均匀正）
    2. soft solve_static 从 hard 解出发，节点位置调整到 soft 版本平衡
    这样 soft Newton 每步的 f_int 才和 f_ext 匹配。
    """
    from .mechanics import solve_static
    dN = net.d * net.N
    fixed = list(fixed_nodes) if fixed_nodes is not None else [0]
    # Step 1: hard solve — 活动集正确
    res_hard = solve_static(net, f_ext=np.zeros(dN), fixed_nodes=fixed,
                            tol_force=1e-8, tol_disp=1e-10,
                            incremental_steps=10, max_iter=300)
    u_hard = (res_hard.nodes - net.nodes).ravel()
    # Step 2: soft solve 从 hard 解出发 — 让 soft tension 真正平衡 f_ext=0
    res_soft = solve_static_soft(net, f_ext=np.zeros(dN), fixed_nodes=fixed,
                                 u0=u_hard, steepness=steepness,
                                 tol_force=1e-8, tol_disp=1e-10,
                                 K_reg=1e-5, incremental_steps=3, max_iter=100,
                                 use_line_search=True)
    if res_soft.converged:
        return (res_soft.nodes - net.nodes).ravel(), fixed
    # fallback: 节点位置不动，但用它做 u0
    return u_hard, fixed

def drive_physics(net: BarNet, f_ext_map: Callable, u_sequence: np.ndarray,
                   fixed_nodes: np.ndarray | None = None,
                   config: DriveConfig | None = None) -> dict:
    """驱动物理储备池 + 返回状态时间序列。
    
    动力学策略：
      1. 先解 f_ext=0 的预张平衡态（用 M1 硬截断 → 保证活动集正确）
      2. 每步：f_ext_t = f_map(u[t]); soft Newton 解平衡; u0 = β 平滑
      3. β=u0_smoothing：越小 → 前一步位移在 Newton 初值里权重越高 → 记忆效应越强
    
    Returns dict:
      "states"      : shape (T, 2N) 节点位移向量（相对初始）
      "tensions"    : shape (T, E)  每步的张力分布
      "u_input"     : shape (T,)    输入序列（回传方便）
      "converged"   : shape (T,)    每步是否收敛（bool）
      "R_norm"      : shape (T,)    每步残差范数
      "iters"       : shape (T,)    每步 Newton 迭代次数
      "fixed_nodes" : list          实际使用的固定节点
    """
    cfg = config or DriveConfig()
    T = len(u_sequence)
    dN = net.d * net.N

    u_prev, actual_fixed = _initial_prestress_state(net, fixed_nodes)

    states = np.zeros((T, dN))
    tensions = np.zeros((T, net.E))
    converged = np.zeros(T, dtype=bool)
    R_norm = np.zeros(T)
    iters_list = np.zeros(T, dtype=int)

    for t in range(T):
        f_t = f_ext_map(float(u_sequence[t]))
        # incremental_steps=1 因为前一步已提供好的 u0 — 直接解完整 f_ext
        res = solve_static_soft(net, f_ext=f_t,
                                fixed_nodes=actual_fixed,
                                u0=u_prev.copy(),
                                steepness=cfg.steepness, K_reg=cfg.K_reg,
                                max_iter=cfg.max_iter, tol_force=cfg.tol_force,
                                incremental_steps=1, use_line_search=True)
        converged[t] = res.converged
        R_norm[t] = res.residual_norm
        iters_list[t] = res.n_iterations
        u_new = (res.nodes - net.nodes).ravel()
        states[t] = u_new
        tensions[t] = res.tensions
        u_prev = (1 - cfg.u0_smoothing) * u_prev + cfg.u0_smoothing * u_new

    return {"states": states, "tensions": tensions, "u_input": u_sequence,
            "converged": converged, "R_norm": R_norm, "iters": iters_list,
            "fixed_nodes": actual_fixed}


# ══════════════════════════════════════════════════════════════════════════════
# 5b. 显式欧拉动力学（真实波动 + 历史耦合）
# ══════════════════════════════════════════════════════════════════════════════

@dataclass
class DynamicsConfig:
    mu_per_length: float = 5e-4   # kg/m 每单位长度质量（决定波速 c=√(T/μ)）
    damping: float = 2.0          # 1/s 阻尼系数 γ（临界阻尼 ≈ 2√(KM)）
    dt: float = 0.005             # s 时间步长
    steepness: float = 30.0       # soft tension-only 陡度

def drive_dynamics_euler(net: BarNet, f_ext_map: Callable, u_sequence: np.ndarray,
                         fixed_nodes: np.ndarray | None = None,
                         config: DynamicsConfig | None = None,
                         linear_control: bool = False) -> dict:
    """显式欧拉牛顿动力学 — 让结构产生真实的振动 + 历史耦合。
    
    物理方程：M·ü + γ·M·u̇ + f_int(u) = f_ext(t)
    时间离散：
      a = M⁻¹(f_ext - f_int - γ·M·v)
      v_new = v + a·dt
      u_new = u + v_new·dt
    
    当 linear_control=True 时，f_int = K_m·u（线性），不取 tension-only。
    
    这和 drive_physics（准静态 soft Newton）不同：准静态每步解平衡，
    状态只由当前 f_ext 决定（无真实历史耦合）；显式欧拉每步积分
    牛顿第二定律，状态同时依赖 u(t), v(t) — 产生真正的递归。
    
    Returns dict:
      "states"    : shape (T, 2N) 位移序列
      "tensions"  : shape (T, E)  张力序列（linear_control 时为 None）
      "velocities": shape (T, 2N) 速度序列
      "u_input"   : shape (T,)    输入序列
    """
    cfg = config or DynamicsConfig()
    T = len(u_sequence)
    dN = net.d * net.N
    N = net.N

    # 质量矩阵（对角，按节点分管长度）
    node_mass = cfg.mu_per_length * (net.Lx / np.sqrt(N)) if net.Lx > 0 else cfg.mu_per_length * 1.0
    M_diag = np.full(dN, node_mass)

    if linear_control:
        B = compatibility_matrix(net).toarray()
        W = np.diag(net.EA / np.maximum(net.lengths0, 1e-30))
        Km = B.T @ W @ B

    u = np.zeros(dN)
    v = np.zeros(dN)
    states = np.zeros((T, dN))
    velocities = np.zeros((T, dN))
    tensions = None if linear_control else np.zeros((T, net.E))

    for t in range(T):
        f_t = f_ext_map(float(u_sequence[t]))
        if linear_control:
            f_int = Km @ u
        else:
            nodes = net.nodes + u.reshape(N, net.d)
            _, f_int = soft_tension(net, nodes, steepness=cfg.steepness)

        a = (f_t - f_int - cfg.damping * M_diag * v) / M_diag
        v = v + a * cfg.dt
        u = u + v * cfg.dt

        states[t] = u
        velocities[t] = v
        if not linear_control:
            nodes_t = net.nodes + u.reshape(N, net.d)
            tensions[t] = soft_tension(net, nodes_t, steepness=cfg.steepness)[0]

    return {"states": states, "velocities": velocities, "tensions": tensions,
            "u_input": u_sequence}


# ══════════════════════════════════════════════════════════════════════════════
# 5. 线性负对照系统（准静态静态版）
# ══════════════════════════════════════════════════════════════════════════════

def drive_linear_system(net: BarNet, f_ext_map: Callable, u_sequence: np.ndarray,
                        fixed_nodes: np.ndarray | None = None,
                        u0_smoothing: float = 0.1) -> dict:
    """纯线性系统：K = Bᵀ W B（所有索段始终紧张，不取 tension-only）。
    
    同一管线，让我们测"同尺寸下线性系统能产生多少 IPC / 非线性"。
    物理储备池的非线性必须显著高于这个基线才算数。
    """
    B = compatibility_matrix(net).toarray()
    W = np.diag(net.EA / np.maximum(net.lengths0, 1e-30))
    K = B.T @ W @ B  # dense

    dN = net.d * net.N
    T_len = len(u_sequence)

    free_mask = np.ones(dN, dtype=bool)
    if fixed_nodes is not None:
        for i in fixed_nodes:
            free_mask[net.d*i : net.d*(i+1)] = False
    N_free = int(free_mask.sum())
    K_ff = K[free_mask][:, free_mask]

    states = np.zeros((T_len, dN))
    u_prev = np.zeros(dN)

    for t in range(T_len):
        f_t = f_ext_map(float(u_sequence[t]))
        f_free = f_t[free_mask]
        u_free = np.linalg.solve(K_ff, f_free)
        u_new = np.zeros(dN)
        u_new[free_mask] = u_free
        states[t] = u_new
        # 线性系统无非线性，纯几何传播 — 平滑只引入纯线性历史
        u_prev = (1 - u0_smoothing) * u_prev + u0_smoothing * u_new

    return {"states": states, "u_input": u_sequence,
            "converged": np.ones(T_len, dtype=bool),
            "R_norm": np.zeros(T_len)}


# ══════════════════════════════════════════════════════════════════════════════
# 6. IPC 谱 & 总记忆容量（复刻 ReservoirPy memory_capacity 协议）
# ══════════════════════════════════════════════════════════════════════════════

def _ridge_fit(X: np.ndarray, Y: np.ndarray, alpha: float = 1e-5) -> np.ndarray:
    """Ridge 回归（含截距列）。X shape (N,D), Y shape (N,) 或 (N,O)。"""
    Xa = np.column_stack([np.ones(len(X)), X])
    reg = alpha * np.eye(Xa.shape[1])
    reg[0, 0] = 0  # 截距不正则
    return np.linalg.solve(Xa.T @ Xa + reg, Xa.T @ Y)

def _ridge_predict(X: np.ndarray, W: np.ndarray) -> np.ndarray:
    Xa = np.column_stack([np.ones(len(X)), X])
    return Xa @ W

def ipc_spectrum(states: np.ndarray, input_signal: np.ndarray,
                 k_max: int = 30, washout: int = 500,
                 test_size: int | float = 0.2,
                 ridge_alpha: float = 1e-5,
                 readout_dim: int | None = None) -> np.ndarray:
    """计算 IPC 谱 {IPC_k = corr²(u(t-k), z_k(t))} 对 k=1..k_max。
    
    对齐 ReservoirPy memory_capacity 协议：
      - 输入 u(t) → reservoir 状态 → Ridge 读出层 → 预测 u(t-k)
      - IPC_k = ρ²(predicted u(t-k), true u(t-k))
      - Total MC = Σ IPC_k
    
    参数：
      states : shape (T, D)，物理储备池每步的状态向量（位移/张力）
      input_signal : shape (T,)，驱动输入
      k_max : 最大延迟步数（通常 = 2×reservoir_state_dim）
      washout : 训练前丢弃步数（让储备池进入稳态）
      readout_dim : 如果指定，用 PCA 投影到这个维度再读出
      
    Returns:
      IPC : shape (k_max,)，IPC[k] 对应 k+1 步延迟
    """
    T = len(input_signal)
    if readout_dim and readout_dim < states.shape[1]:
        # 简单 PCA 投影
        mean_s = states[:washout].mean(axis=0)
        Xc = states[:washout] - mean_s
        U, _, Vt = np.linalg.svd(Xc, full_matrices=False)
        states_pca = (states - mean_s) @ Vt[:readout_dim].T
        X = states_pca[washout:]
    else:
        X = states[washout:]

    u = np.asarray(input_signal, float)
    u_delayed = u[washout:]  # 对齐

    if isinstance(test_size, float):
        test_len = round(len(u_delayed) * test_size)
    else:
        test_len = test_size
    train_end = len(u_delayed) - test_len

    ipc = np.zeros(k_max)
    for k in range(1, k_max + 1):
        target = np.roll(u_delayed, k)  # u(t-k)
        # 前 k 步 target 不可用（边界效应）
        valid = np.arange(k, len(u_delayed))

        X_train = X[valid[valid < train_end]]
        Y_train = target[valid[valid < train_end]]
        X_test = X[valid[valid >= train_end]]
        Y_test = target[valid[valid >= train_end]]

        if len(X_train) < 10 or len(X_test) < 5:
            ipc[k - 1] = 0.0
            continue

        Wout = _ridge_fit(X_train, Y_train, ridge_alpha)
        Y_pred = _ridge_predict(X_test, Wout)

        # corr²（需要 Y_pred 和 Y_test 方差都 > 0）
        if np.std(Y_test) < 1e-15 or np.std(Y_pred) < 1e-15:
            ipc[k - 1] = 0.0
            continue
        r = np.corrcoef(Y_pred, Y_test)[0, 1]
        if np.isnan(r):
            ipc[k - 1] = 0.0
        else:
            ipc[k - 1] = r * r
    return ipc

def total_memory_capacity(ipc: np.ndarray) -> float:
    """MC = Σ IPC_k，Jaeger 2001 定义。"""
    return float(np.sum(ipc))


# ══════════════════════════════════════════════════════════════════════════════
# 7. 非线性阶数（多项式读出层交叉验证）
# ══════════════════════════════════════════════════════════════════════════════

def polynomial_features(X: np.ndarray, q: int) -> np.ndarray:
    """构造多项式展开 (x, x², x³, ..., x^q) — 对每个 state dimension。
    
    对物理储备池，state 通常是高维 (2N >> 1)。我们先降维到 1 个标量（用
    第一个主成分），然后做多项式展开。这样非线性阶数估计更稳定。
    """
    if X.ndim != 2:
        raise ValueError("X must be 2D (T, D)")
    # 第一个主成分投影
    mean = X.mean(axis=0)
    Xc = X - mean
    _, _, Vt = np.linalg.svd(Xc, full_matrices=False)
    pc1 = Xc @ Vt[0]  # shape (T,)
    # 多项式展开
    cols = [pc1]
    for power in range(2, q + 1):
        cols.append(pc1 ** power)
    return np.column_stack(cols)  # shape (T, q)

def nonlinear_order(states: np.ndarray, input_signal: np.ndarray,
                    washout: int = 500, target_delay: int = 1,
                    q_max: int = 5, ridge_alpha: float = 1e-5,
                    tolerance: float = 0.01) -> dict:
    """估计非线性阶数 q*：最小的 q 使得多项式读出层能很好预测 u(t-k)。
    
    策略：
      对每个 q∈[1, q_max]：
        - 构造多项式特征 [pc1, pc1², ..., pc1^q]
        - Ridge 回归 → 预测 u(t-k)
        - 算 R² = 1 - MSE / Var(target)
      q* = 第一个使得 R²(q+1) - R²(q) < tolerance 的 q
      
    如果 q*=1 → 线性系统；q*=2 → 存在二次非线性；q*≥3 → 强非线性。
    
    Returns:
      dict with keys: q_star, r2_curve (R² vs q), is_nonlinear, dominant_power
    """
    u = np.asarray(input_signal, float)
    pc_features = polynomial_features(states, q_max)  # shape (T, q_max)

    target = np.roll(u, target_delay)
    valid = np.arange(target_delay, len(u))
    # train/test split（和 IPC 一致）
    split = 0.8
    n_total = len(valid)
    n_train = int(0.8 * n_total)
    train_idx = valid[:n_train - target_delay] - washout
    test_idx = valid[n_train:] - washout

    # 安全裁剪（因为 states 是从 washout 开始的）
    T_aligned = len(u) - washout
    train_idx = train_idx[(train_idx >= 0) & (train_idx < T_aligned)]
    test_idx = test_idx[(test_idx >= 0) & (test_idx < T_aligned)]
    target_shifted = target[washout:]

    Y_train = target_shifted[train_idx]
    Y_test = target_shifted[test_idx]

    r2_curve = np.zeros(q_max)
    for q in range(1, q_max + 1):
        X_poly = pc_features[:, :q]
        Wout = _ridge_fit(X_poly[train_idx], Y_train, ridge_alpha)
        Y_pred = _ridge_predict(X_poly[test_idx], Wout)
        ss_res = np.sum((Y_test - Y_pred) ** 2)
        ss_tot = np.sum((Y_test - Y_test.mean()) ** 2)
        r2_curve[q - 1] = 1.0 - ss_res / ss_tot if ss_tot > 1e-15 else 0.0

    # 找 q*：第一个增量 < tolerance
    q_star = q_max
    for q in range(1, q_max):
        if r2_curve[q] - r2_curve[q - 1] < tolerance:
            q_star = q
            break

    return {
        "q_star": q_star,
        "r2_curve": r2_curve,
        "is_nonlinear": q_star >= 2,
        "dominant_power": q_star,
    }


# ══════════════════════════════════════════════════════════════════════════════
# 8. 工作点扫描主函数
# ══════════════════════════════════════════════════════════════════════════════

@dataclass
class WorkPointConfig:
    L: int = 4
    kind: str = "square"
    prestrain: float = 0.05      # ε_pre
    force_alpha: float = 0.01   # 输入→力标度因子（N per unit input）
    driver_fraction: float = 0.1 # % 节点作为驱动点
    steepness: float = 20.0
    n_steps: int = 2000
    k_max: int = 20
    washout: int = 300
    readout_dim: int | None = 20  # None = 全状态
    seed: int = 0

def _pick_driver_nodes(N: int, fraction: float, rng: np.random.Generator) -> list[int]:
    n_driver = max(2, int(round(N * fraction)))
    idx = rng.choice(N, n_driver, replace=False)
    return sorted(idx.tolist())

def scan_work_points(cfgs: list[WorkPointConfig]) -> list[dict]:
    """跑一组工作点，返回每个点的 IPC / MC / 非线性阶数 / 负对照。"""
    results = []
    for i, cfg in enumerate(cfgs):
        rng = np.random.default_rng(cfg.seed)
        net = make_bar_net(cfg.L, cfg.kind, prestrain=cfg.prestrain)
        N = net.N
        drivers = _pick_driver_nodes(N, cfg.driver_fraction, rng)
        f_map = build_drive_mapping(net, drivers, alpha=cfg.force_alpha)
        u_seq = uniform_input_sequence(cfg.n_steps, seed=cfg.seed)

        print(f"[{i+1}/{len(cfgs)}] {cfg.kind} L={cfg.L} ε_pre={cfg.prestrain:.3f} "
              f"α={cfg.force_alpha}N → physics drive ...", end=" ", flush=True)
        drive_cfg = DriveConfig(steepness=cfg.steepness)
        phys = drive_physics(net, f_map, u_seq, config=drive_cfg)
        conv_rate = phys["converged"].mean()
        print(f"conv_rate={conv_rate:.1%}", flush=True)

        print(f"   linear negative control ...", end=" ", flush=True)
        lin = drive_linear_system(net, f_map, u_seq)

        # IPC 谱（物理 vs 线性）
        ipc_phys = ipc_spectrum(phys["states"], u_seq, k_max=cfg.k_max,
                                washout=cfg.washout, readout_dim=cfg.readout_dim)
        ipc_lin = ipc_spectrum(lin["states"], u_seq, k_max=cfg.k_max,
                               washout=cfg.washout, readout_dim=cfg.readout_dim)
        mc_phys = total_memory_capacity(ipc_phys)
        mc_lin = total_memory_capacity(ipc_lin)

        # 非线性阶数
        print(f"   nonlinearity analysis ...", end=" ", flush=True)
        nl_phys = nonlinear_order(phys["states"], u_seq, washout=cfg.washout,
                                   target_delay=1, q_max=5)
        nl_lin = nonlinear_order(lin["states"], u_seq, washout=cfg.washout,
                                  target_delay=1, q_max=5)
        print(f"done: MC_phys={mc_phys:.2f}, MC_lin={mc_lin:.2f}, "
              f"q_phys={nl_phys['q_star']}, q_lin={nl_lin['q_star']}", flush=True)

        # 状态统计（看活动张力水平）
        T_mean = phys["tensions"].mean()
        T_std = phys["tensions"].std()

        results.append({
            "cfg": cfg,
            "net": net,
            "driver_nodes": drivers,
            "phys_states": phys["states"],
            "phys_tensions": phys["tensions"],
            "phys_conv_rate": conv_rate,
            "phys_R_norm_mean": phys["R_norm"].mean(),
            "phys_IPC": ipc_phys,
            "phys_MC": mc_phys,
            "phys_nonlinear": nl_phys,
            "phys_T_mean": float(T_mean),
            "phys_T_std": float(T_std),
            "lin_states": lin["states"],
            "lin_IPC": ipc_lin,
            "lin_MC": mc_lin,
            "lin_nonlinear": nl_lin,
        })

    return results
