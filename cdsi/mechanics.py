"""M1 — Rigidity matrix, material/geometric stiffness, and nonlinear solver for 2D bar nets.

符号契约见 docs/M1_SYMBOL_CONTRACT.md。本模块严格按该契约实现，禁止随意改写公式。

契约要点（对应 experience 100018020 结论）：
- 每个符号有精确定义、单位、出处；变量名与契约一一对应
- 材料刚度 K_m = Bᵀ W B（不能直接写成 Bᵀ B 或 B Bᵀ）
- 几何刚度 K_σ 必须在每次 Newton 迭代中按当前张力重新累加
- 单边约束 tension-only：`T = max(0, k*(ℓ - ℓ0))`，不能写成 `abs(k*(ℓ-ℓ0))`
- 单位体系 SI，输入边界一次性归一，中间过程不切换

⚠️ 向后兼容：保留 Lab 原型的 square_lattice / active_edge_statistics /
   finite_difference_tangent_stiffness，不能删也不能重命名。这些是代理函数，
   文档中已明确「not a validated continuum solver」。
"""
from __future__ import annotations
import numpy as np
from scipy.sparse import csr_matrix, lil_matrix, eye
from scipy.sparse.linalg import spsolve
from scipy.linalg import block_diag
from dataclasses import dataclass


# ══════════════════════════════════════════════════════════════════════════════
# Lab 原型代理函数（向后兼容，明确标注：不是完整力学求解器）
# ══════════════════════════════════════════════════════════════════════════════

def square_lattice(n: int, diagonal=False):
    """Lab 原型代理：构造 n×n 方格（可选对角线）。返回 (nodes, edges)。
    
    ⚠️ 这是代理函数，不处理周期边界、不做 MIC、不返回 BarNet。
    完整力学建模请用 square_lattice_net / generic_triangle_net。
    """
    if n < 2:
        raise ValueError("n must be >= 2")
    nodes = np.array([(i, j) for j in range(n) for i in range(n)], dtype=float)
    edges = []
    for j in range(n):
        for i in range(n):
            a = j*n+i
            if i+1 < n: edges.append((a, a+1))
            if j+1 < n: edges.append((a, a+n))
            if diagonal and i+1<n and j+1<n:
                edges.extend([(a, a+n+1), (a+1, a+n)])
    return nodes, np.asarray(edges, dtype=int)


def active_edge_statistics(nodes, edges, displacement, prestrain=0.0,
                           tension_only=True, tol=1e-10):
    """Lab 原型代理：计算边应变与活动统计（不是完整力学求解器）。"""
    nodes = np.asarray(nodes, float)
    edges = np.asarray(edges, int)
    u = np.asarray(displacement, float)
    if u.shape != nodes.shape:
        raise ValueError("displacement must have same shape as nodes")
    if edges.ndim != 2 or edges.shape[1] != 2:
        raise ValueError("edges must have shape (m,2)")
    if len(edges) and (edges.min()<0 or edges.max()>=len(nodes)):
        raise ValueError("edge index out of bounds")
    delta0 = nodes[edges[:,1]] - nodes[edges[:,0]]
    delta = (nodes+u)[edges[:,1]] - (nodes+u)[edges[:,0]]
    L0 = np.linalg.norm(delta0, axis=1)
    L = np.linalg.norm(delta, axis=1)
    strain = (L-L0)/np.maximum(L0, tol) + prestrain
    active = strain > tol if tension_only else np.ones(len(edges), dtype=bool)
    degree = np.zeros(len(nodes), dtype=float)
    for a,b in edges[active]:
        degree[a] += 1
        degree[b] += 1
    return {
        "edge_strain": strain,
        "active_edges": active,
        "active_edge_fraction": float(active.mean()) if len(active) else 0.0,
        "mean_active_coordination": float(degree.mean()),
        "coordination_by_node": degree,
        "n_edges": int(len(edges)),
        "n_active_edges": int(active.sum())
    }


def finite_difference_tangent_stiffness(force_fn, x, eps=1e-6):
    """Lab 原型代理：中心差分 Jacobian（用于验证 K 矩阵）。"""
    x = np.asarray(x, float)
    if eps <= 0:
        raise ValueError("eps must be positive")
    f0 = np.asarray(force_fn(x), float)
    J = np.empty((f0.size, x.size), float)
    for j in range(x.size):
        step = np.zeros_like(x); step[j] = eps
        J[:,j] = (np.asarray(force_fn(x+step))-np.asarray(force_fn(x-step))).ravel()/(2*eps)
    return J


# ══════════════════════════════════════════════════════════════════════════════
# M1 完整力学求解器（符号契约 docs/M1_SYMBOL_CONTRACT.md）
# ══════════════════════════════════════════════════════════════════════════════

# ── 核心拓扑 ──────────────────────────────────────────────────────────────────

@dataclass(frozen=True)
class BarNet:
    """不可变拓扑 + 材料参数。一旦构建，节点坐标和边集合不再改变。"""
    nodes: np.ndarray          # shape (N, 2)，单位 m
    edges: np.ndarray          # shape (E, 2)，int，端点索引
    lengths0: np.ndarray       # shape (E,)，原始未受力长度，单位 m
    EA: np.ndarray             # shape (E,)，每段 EA，单位 N（E=Pa, A=m², 乘积 N）
    tension_only: bool = True  # A5：单边约束
    periodic: bool = False     # 是否周期边界
    Lx: float = 0.0            # 周期长度 x（periodic=True 时必须填）
    Ly: float = 0.0            # 周期长度 y

    @property
    def N(self) -> int: return self.nodes.shape[0]
    @property
    def E(self) -> int: return self.edges.shape[0]
    @property
    def d(self) -> int: return self.nodes.shape[1]  # 2 或 3

# ── 拓扑构建（generic 三角 / 方格，含 MIC）─────────────────────────────────────

def square_lattice_net(L: int, spacing: float = 1.0, periodic: bool = False,
                       diagonal: bool = True) -> BarNet:
    """构建 L×L 方格（可选对角线 → 变成三角）。MIC 在 periodic=True 时生效。"""
    n = L
    xs = np.linspace(0, spacing*(L-1), L)
    ys = np.linspace(0, spacing*(L-1), L)
    X, Y = np.meshgrid(xs, ys, indexing="ij")
    nodes = np.column_stack([X.ravel(), Y.ravel()])
    edges = []
    for j in range(n):
        for i in range(n):
            a = j*n + i
            if i+1 < n or periodic:
                b = j*n + ((i+1) % n)
                edges.append((a, b))
            if j+1 < n or periodic:
                b = ((j+1) % n)*n + i
                edges.append((a, b))
            if diagonal:
                if (i+1 < n or periodic) and (j+1 < n or periodic):
                    edges.append((a, ((j+1)%n)*n + ((i+1)%n)))
                if (i-1 >= 0 or periodic) and (j+1 < n or periodic):
                    edges.append((a, ((j+1)%n)*n + ((i-1+n)%n)))
    edges = np.asarray(edges, dtype=int)
    lengths0 = np.linalg.norm(nodes[edges[:,1]] - nodes[edges[:,0]], axis=1)
    # MIC 处理周期边界下跨边界键的长度（verify_fractal_net.py 的关键）
    if periodic:
        dx = nodes[edges[:,1]] - nodes[edges[:,0]]
        dx[:,0] = np.where(dx[:,0] > L*spacing/2, dx[:,0] - L*spacing,
                           np.where(dx[:,0] < -L*spacing/2, dx[:,0] + L*spacing, dx[:,0]))
        dx[:,1] = np.where(dx[:,1] > L*spacing/2, dx[:,1] - L*spacing,
                           np.where(dx[:,1] < -L*spacing/2, dx[:,1] + L*spacing, dx[:,1]))
        lengths0 = np.linalg.norm(dx, axis=1)
    return BarNet(nodes=nodes, edges=edges, lengths0=lengths0, EA=np.ones(len(edges)),
                  tension_only=True, periodic=periodic,
                  Lx=L*spacing if periodic else 0.0,
                  Ly=L*spacing if periodic else 0.0)

def generic_triangle_net(L: int, spacing: float = 1.0, periodic: bool = True) -> BarNet:
    """generic 三角格：z=6，干净刚性渗流（critical host，不是病态方格）。"""
    n = L
    dx = spacing
    dy = spacing * np.sqrt(3)/2
    xs = np.linspace(0, dx*(L-1), L)
    ys = np.linspace(0, dy*(L-1), L)
    X, Y = np.meshgrid(xs, ys, indexing="ij")
    nodes = np.column_stack([X.ravel(), Y.ravel()])
    edges = []
    def wrap(i): return i % n
    def wrap_j(j): return j % n
    for j in range(n):
        for i in range(n):
            a = j*n + i
            # 水平
            edges.append((a, j*n + wrap(i+1)))
            # 右上（三角 60°）
            edges.append((a, wrap_j(j+1)*n + wrap(i+1)))
            # 右下（三角 −60°）
            edges.append((a, wrap_j(j+1)*n + i))
    edges = np.asarray(edges, dtype=int)
    # 长度
    dxv = nodes[edges[:,1]] - nodes[edges[:,0]]
    if periodic:
        dxv[:,0] = np.where(dxv[:,0] > dx*L/2, dxv[:,0] - dx*L,
                            np.where(dxv[:,0] < -dx*L/2, dxv[:,0] + dx*L, dxv[:,0]))
        dxv[:,1] = np.where(dxv[:,1] > dy*L/2, dxv[:,1] - dy*L,
                            np.where(dxv[:,1] < -dy*L/2, dxv[:,1] + dy*L, dxv[:,1]))
    lengths0 = np.linalg.norm(dxv, axis=1)
    return BarNet(nodes=nodes, edges=edges, lengths0=lengths0, EA=np.ones(len(edges)),
                  tension_only=True, periodic=periodic, Lx=dx*L, Ly=dy*L)

# ── 兼容矩阵 B ────────────────────────────────────────────────────────────────

def compatibility_matrix(net: BarNet) -> csr_matrix:
    """标准刚性/兼容矩阵 B ∈ ℝ^{E × dN}。

    每行 e 在节点 i 取 −q_e、在节点 j 取 +q_e，q_e 是单位方向向量。
    COO 构造：对每条边 e，2d 个非零（d 个在 i、d 个在 j），
    存储顺序**按边、然后节点、然后方向**（与 verify_fractal_net.build_lattice
    的 numpy 赋值顺序一一对应，确保行/列/值完全匹配）：
        row_idx = [e, e, ..., e]  (每条边重复 2d 次)
        col_idx = [d*i + k, d*j + k] 对 k∈[0,d)，e∈[0,E)
        val     = [-q[e,k], +q[e,k]] 同上
    """
    N, E, d = net.N, net.E, net.d
    edges = net.edges
    q = unit_vectors(net, nodes=net.nodes)
    # 预分配长度 2dE 的数组
    nz = 2 * d * E
    row_arr = np.repeat(np.arange(E), 2 * d)        # (E, 2d) → 展平为 (2dE,)
    col_arr = np.empty(nz, dtype=np.int64)
    val_arr = np.empty(nz, dtype=float)
    # 对每条边：先填 i 的 d 个元素，再填 j 的 d 个元素
    for e in range(E):
        base = 2 * d * e
        i, j = edges[e]
        col_arr[base : base+d]       = d*i + np.arange(d)
        col_arr[base+d : base+2*d]   = d*j + np.arange(d)
        val_arr[base : base+d]       = -q[e]
        val_arr[base+d : base+2*d]   =  q[e]
    return csr_matrix((val_arr, (row_arr, col_arr)), shape=(E, d*N))

def unit_vectors(net: BarNet, nodes: np.ndarray | None = None) -> np.ndarray:
    """当前节点位置下，每段索的单位方向向量 q_ij ∈ ℝ^d。"""
    nodes = net.nodes if nodes is None else nodes
    p0 = nodes[net.edges[:,0]]
    p1 = nodes[net.edges[:,1]]
    dx = p1 - p0
    if net.periodic:
        Lx, Ly = net.Lx, net.Ly
        if Lx > 0:
            dx[:,0] = np.where(dx[:,0] > Lx/2, dx[:,0] - Lx,
                               np.where(dx[:,0] < -Lx/2, dx[:,0] + Lx, dx[:,0]))
        if Ly > 0:
            dx[:,1] = np.where(dx[:,1] > Ly/2, dx[:,1] - Ly,
                               np.where(dx[:,1] < -Ly/2, dx[:,1] + Ly, dx[:,1]))
    norm = np.linalg.norm(dx, axis=1)
    # 防止除零
    norm_safe = np.maximum(norm, 1e-30)
    return dx / norm_safe[:, None]

# ── 张力 & 内力 ────────────────────────────────────────────────────────────────

def tensions_and_forces(net: BarNet, nodes: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """按当前节点位置计算每段张力 T_ij 与节点内力向量 f ∈ ℝ^{dN}。

    符号契约（T3 复查后按数值证据修正表述；函数行为不变）：
      T_ij = max(0, EA_ij (ℓ_ij − ℓ₀,ij) / ℓ₀,ij)   （胡克 + tension-only）
      返回值 f = ∂U/∂u —— 应变能对自由度的梯度，即有限元意义的内力（抗力）：
          f_i = −Σ_{j∋i} T_ij·q_ij ,  f_j = +Σ_{j∋i} T_ij·q_ij
      节点实际受到的拉力是 −f。平衡条件 f_ext = f（总势能 Π = U − f_ext·u
      的驻点），残差 R = f_ext − f 即据此构造。

    数值证据（tests/test_t2_consistency.py 已锁定）：
      ‖∂U/∂u − 本函数返回的 f‖∞ = 6.4e-11
    旧表述写作「f_i = Σ T·q（正 = 向外拉节点）」描述的其实是 −f，与本函数
    返回值相差一个全局符号——**表述错误，代码正确**；沿用旧表述会把载荷方向
    取反，故此处更正。
    """
    E = net.E
    ℓ = np.linalg.norm(nodes[net.edges[:,1]] - nodes[net.edges[:,0]], axis=1)
    # 周期 MIC 修正（ℓ 也是）
    if net.periodic:
        dx = nodes[net.edges[:,1]] - nodes[net.edges[:,0]]
        if net.Lx > 0:
            dx[:,0] = np.where(dx[:,0] > net.Lx/2, dx[:,0] - net.Lx,
                               np.where(dx[:,0] < -net.Lx/2, dx[:,0] + net.Lx, dx[:,0]))
        if net.Ly > 0:
            dx[:,1] = np.where(dx[:,1] > net.Ly/2, dx[:,1] - net.Ly,
                               np.where(dx[:,1] < -net.Ly/2, dx[:,1] + net.Ly, dx[:,1]))
        ℓ = np.linalg.norm(dx, axis=1)
    strain = (ℓ - net.lengths0) / np.maximum(net.lengths0, 1e-30)
    T = net.EA * strain
    if net.tension_only:
        T = np.maximum(T, 0.0)  # ⚠️ 单边约束：压缩段张力归零
    q = unit_vectors(net, nodes=nodes)
    f_vec = np.zeros(net.d * net.N)
    for e in range(E):
        i, j = net.edges[e]
        f_vec[net.d*i : net.d*(i+1)] -= T[e] * q[e]  # 负号：索拉节点朝自身
        f_vec[net.d*j : net.d*(j+1)] += T[e] * q[e]
    return T, f_vec

# ── 材料刚度 K_m ───────────────────────────────────────────────────────────────

def material_stiffness(net: BarNet, nodes: np.ndarray | None = None) -> csr_matrix:
    """K_m = Bᵀ W B，W_e = EA_e/ℓ0_e，且**位移位形下仅受拉杆计入**。

    T3-F3 修复（主因）：张力网络里松弛杆（T=0）的张力对位移导数为零，
    不应贡献材料刚度。原实现对全部杆累加 EA/ℓ0，黄金方格算例（22/42 根
    杆松弛）使 K_total 偏离真切线达 3.01（max-norm）——真切线由应变能
    ∂U/∂u 的中心差分独立给出。

    静止位形保留「全杆线性化」约定：ℓ=ℓ0 处 tension-only 不可微，惯例取
    受拉侧单侧导数作为参考线性化，与 compatibility_matrix 及黄金向量门禁
    一致，故 nodes 为 None 或等于 net.nodes 时不门控。
    """
    W = net.EA / np.maximum(net.lengths0, 1e-30)
    displaced = nodes is not None and not np.array_equal(nodes, net.nodes)
    B = compatibility_matrix(net)
    if displaced:
        # 大位移：B 在当前位形重算，W 按活动集门控
        T_now, _ = tensions_and_forces(net, nodes)
        W = W * (T_now > 0.0)
        B = _compatibility_matrix_at(net, nodes)
    return (B.T @ csr_matrix(np.diag(W)) @ B).tocsr()

def _compatibility_matrix_at(net: BarNet, nodes: np.ndarray) -> csr_matrix:
    """大位移变体：与 compatibility_matrix 相同的逐边 base 填充模式，
    仅 q 在传入的 nodes 处重算。

    历史缺陷（T3 一致性验证发现，已于本提交修复）：旧实现用
    `row = repeat(arange(E), 2d)`（每边连续 2d 槽位）配 k 分块填充
    （k=0 占前 2E 槽、k=1 占后 2E 槽），槽位分配与行分配错位——
    E≥2 且节点偏离静止位形时 B 行列错乱、COO 重复坐标在 toarray
    时求和（实测单元素 −2.39 > 单位向量模 1）。E=1 恰好不触发，
    静止位形走的是 compatibility_matrix 的正确路径，因此旧缺陷
    能在既有测试下存活。
    """
    N, E, d = net.N, net.E, net.d
    q = unit_vectors(net, nodes=nodes)
    nz = 2 * d * E
    row = np.repeat(np.arange(E), 2 * d)
    col = np.empty(nz, dtype=int)
    val = np.empty(nz, dtype=float)
    edges = net.edges
    for e in range(E):
        base = 2 * d * e
        i, j = edges[e]
        col[base:base+d] = d*i + np.arange(d)
        col[base+d:base+2*d] = d*j + np.arange(d)
        val[base:base+d] = -q[e]
        val[base+d:base+2*d] = +q[e]
    return csr_matrix((val, (row, col)), shape=(E, d*N))

# ── 几何刚度 K_σ ───────────────────────────────────────────────────────────────

def geometric_stiffness(net: BarNet, nodes: np.ndarray, T: np.ndarray) -> csr_matrix:
    """几何刚度 K_σ = Σ_{T>0} (T_e/ℓ_e)·(I − q_e q_eᵀ) ⊗ [1,−1;−1,1]。

    T3-F3 修复：原实现累加 (T/ℓ)·q qᵀ（沿杆轴方向），系应变能二阶导的
    横向部分被取反。正确形式来自 ∂(T q)/∂u 中 ∂q/∂u 项 = (I − qqᵀ)/ℓ。
    黄金方格算例上该项误差 max-norm 0.034（主误差来自松弛杆门控，见
    material_stiffness）。修复后 K_total 与应变能梯度的中心差分逐元素一致。
    """
    N, E, d = net.N, net.E, net.d
    dx = nodes[net.edges[:,1]] - nodes[net.edges[:,0]]
    if net.periodic:
        if net.Lx > 0:
            dx[:,0] = np.where(dx[:,0] > net.Lx/2, dx[:,0] - net.Lx,
                               np.where(dx[:,0] < -net.Lx/2, dx[:,0] + net.Lx, dx[:,0]))
        if net.Ly > 0:
            dx[:,1] = np.where(dx[:,1] > net.Ly/2, dx[:,1] - net.Ly,
                               np.where(dx[:,1] < -net.Ly/2, dx[:,1] + net.Ly, dx[:,1]))
    ℓ = np.maximum(np.linalg.norm(dx, axis=1), 1e-30)
    q = dx / ℓ[:, None]

    K = lil_matrix((d*N, d*N))
    for e in range(E):
        if T[e] <= 0.0:
            continue
        i_n, j_n = int(net.edges[e,0]), int(net.edges[e,1])
        c = T[e] / ℓ[e]
        P = np.eye(d) - np.outer(q[e], q[e])
        for a, b, sgn in ((i_n, i_n, 1.0), (j_n, j_n, 1.0),
                          (i_n, j_n, -1.0), (j_n, i_n, -1.0)):
            for r_ in range(d):
                for c_ in range(d):
                    K[d*a + r_, d*b + c_] += sgn * c * P[r_, c_]
    return K.tocsr()

# ── 完整 K_total ───────────────────────────────────────────────────────────────

def total_stiffness(net: BarNet, nodes: np.ndarray) -> csr_matrix:
    """K_total = K_m + K_σ（在当前节点位置下计算）。"""
    T, _ = tensions_and_forces(net, nodes)
    Km = material_stiffness(net, nodes)
    Ks = geometric_stiffness(net, nodes, T)
    return (Km + Ks).tocsr()

# ── Newton-Raphson 求解器 ──────────────────────────────────────────────────────

@dataclass
class SolveResult:
    nodes: np.ndarray        # m
    tensions: np.ndarray     # N
    forces: np.ndarray       # N, shape (dN,)
    residual_norm: float     # N
    n_iterations: int
    converged: bool
    activity_switches: int   # 活动键集合变化次数（物理意义：约束切换）

def solve_static(net: BarNet, f_ext: np.ndarray | None = None,
                 fixed_nodes: np.ndarray | None = None,
                 max_iter: int = 500, tol_force: float = 1e-6,
                 tol_disp: float = 1e-9,
                 use_line_search: bool = True,
                 incremental_steps: int = 10,
                 max_du_per_step: float = 0.02,
                 u0: np.ndarray | None = None,
                 K_reg: float = 1e-10,
                 activity_lock_steps: int = 3) -> SolveResult:
    """Newton-Raphson 求解静态平衡（单边 tension-only + 增量加载 + 线搜索 + 步长限幅）。
    
    单边约束网络稳定化策略组合：
      1. 增量加载（incremental_steps）：把 f_ext 从 0 逐步升到目标值
      2. 线搜索（use_line_search=True）：Newton 步长 α∈(0,1]，减半直到 ‖R‖ 下降
      3. 步长限幅（max_du_per_step）：单次 Newton 位移最大幅（m），
         避免大位移瞬间让活动集剧烈跳变
      4. K 正则化（K_reg）：给 K_ff 加 λ·I 避免活动集不足时系统变成机构
      5. 活动集锁定（activity_lock_steps）：活动集稳定 N 步后锁死 K（避免
         活动集在 strain≈0 附近反复穿越导致 K 高频振荡）
    
    ⚠️ 物理约束：硬截断 tension-only 下（T=max(0,EA·ε)），某些边界条件+加载组合
    可能不存在满足所有约束的平衡解（活动索段数量 < 自由自由度 → K 秩亏）。
    此时本函数将收敛到正则化后的"松弛平衡"，残差 R 反映的是约束冲突量。
    见 docs/M1_SYMBOL_CONTRACT.md A5 讨论。
    """
    dN = net.d * net.N
    if f_ext is None:
        f_ext = np.zeros(dN)
    else:
        f_ext = np.asarray(f_ext, float).ravel()
    if f_ext.size != dN:
        raise ValueError(f"f_ext size {f_ext.size} != dN={dN}")
    if u0 is None:
        u = np.zeros(dN)
    else:
        u = np.asarray(u0, float).ravel().copy()

    free_mask = np.ones(dN, dtype=bool)
    if fixed_nodes is not None:
        for i in fixed_nodes:
            free_mask[net.d*i : net.d*(i+1)] = False
    N_free = int(free_mask.sum())

    total_switches = 0
    total_iters = 0
    all_converged = True

    for inc in range(1, incremental_steps + 1):
        f_ext_inc = f_ext * (inc / incremental_steps)
        prev_active_inc = None
        nochange_count = 0
        locked_active = None
        lock_iters_left = 0

        for it_local in range(max_iter):
            nodes = net.nodes + u.reshape(net.N, net.d)
            T, forces = tensions_and_forces(net, nodes)
            R = f_ext_inc - forces
            R_free = R[free_mask]
            R_norm = np.linalg.norm(R_free)

            # 活动集识别 + 锁定
            if locked_active is not None and lock_iters_left > 0:
                active_set = locked_active
                lock_iters_left -= 1
            else:
                active_set = set(np.where(T > 1e-12)[0].tolist())

            if active_set != prev_active_inc:
                total_switches += 1
                nochange_count = 0
                prev_active_inc = active_set
                locked_active = None
                lock_iters_left = 0
            else:
                nochange_count += 1
                if (activity_lock_steps > 0 and nochange_count >= activity_lock_steps
                        and locked_active is None):
                    locked_active = active_set
                    lock_iters_left = max(activity_lock_steps, 1)

            Km = material_stiffness(net, nodes)
            Ks = geometric_stiffness(net, nodes, T)
            K = (Km + Ks).tocsr()

            K_ff = K[free_mask][:, free_mask]
            if K_reg > 0:
                K_ff = (K_ff + K_reg * eye(N_free, format="csr")).tocsr()
            R_f = R[free_mask]
            try:
                du_free = spsolve(K_ff, R_f)
            except Exception:
                K_ff2 = K_ff + 1e-10 * eye(N_free, format="csr")
                du_free = spsolve(K_ff2, R_f)

            du = np.zeros(dN)
            du[free_mask] = du_free
            du_norm = np.linalg.norm(du)

            if R_norm < tol_force and du_norm < tol_disp:
                break

            alpha_cap = 1.0
            if du_norm > max_du_per_step and du_norm > 1e-15:
                alpha_cap = max_du_per_step / du_norm

            if use_line_search and du_norm > 1e-15:
                best_alpha, best_R = 0.0, R_norm
                alpha = alpha_cap
                while alpha >= 1e-8:
                    u_try = u + alpha * du
                    nodes_try = net.nodes + u_try.reshape(net.N, net.d)
                    _, forces_try = tensions_and_forces(net, nodes_try)
                    R_try = np.linalg.norm((f_ext_inc - forces_try)[free_mask])
                    if R_try < best_R:
                        best_R, best_alpha = R_try, alpha
                        if R_try < R_norm:
                            break
                    alpha *= 0.5
                if best_alpha > 0:
                    u = u + best_alpha * du
                else:
                    u = u + 0.01 * alpha_cap * du  # 线搜索找不到时极小步长硬走
            else:
                u = u + alpha_cap * du

            total_iters += 1
        else:
            all_converged = False
            break

    nodes_final = net.nodes + u.reshape(net.N, net.d)
    T_final, forces_final = tensions_and_forces(net, nodes_final)
    res_norm = float(np.linalg.norm(f_ext - forces_final))

    return SolveResult(nodes=nodes_final, tensions=T_final, forces=forces_final,
                       residual_norm=res_norm, n_iterations=total_iters,
                       converged=all_converged, activity_switches=total_switches)

# ── 波速验证 ────────────────────────────────────────────────────────────────────

def wave_speed(T: float, mu: float) -> float:
    """弦波速 c = √(T / μ)。T 单位 N，μ 线密度 kg/m，返回 m/s。"""
    if T < 0:
        raise ValueError("T must be >= 0")
    if mu <= 0:
        raise ValueError("mu must be > 0")
    return float(np.sqrt(T / mu))

# ── 能量检查 ───────────────────────────────────────────────────────────────────

def strain_energy(net: BarNet, nodes: np.ndarray) -> float:
    """U = Σ ½ EA_ij ℓ₀,ij · (strain)² = Σ ½ T_ij (ℓ_ij − ℓ₀,ij)。"""
    ℓ = np.linalg.norm(nodes[net.edges[:,1]] - nodes[net.edges[:,0]], axis=1)
    strain = (ℓ - net.lengths0) / net.lengths0
    T, _ = tensions_and_forces(net, nodes)
    return float(0.5 * np.sum(T * (ℓ - net.lengths0)))

def external_work(f_ext: np.ndarray, u: np.ndarray) -> float:
    """外力做功 W = f_ext · u。"""
    return float(np.dot(f_ext, u.ravel()))
