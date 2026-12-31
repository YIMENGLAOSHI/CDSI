"""T3 — 参考实现（独立推导，非上游代码的移植）。

推导来源：docs/M1_SYMBOL_CONTRACT.md 的符号契约，逐条重写：

  B[e, d*i+k] = −q[e,k]，B[e, d*j+k] = +q[e,k]        （兼容/刚性矩阵定义）
  T_e  = max(0, EA_e (ℓ_e − ℓ0_e) / ℓ0_e)             （胡克 + tension-only）
  f_i  = Σ_{j∋i} T_ij q_ij                            （正 = 向外拉节点）
  K_m  = Bᵀ W B，W = diag(EA_e / ℓ0_e)                （材料刚度）
  K    = −∂f/∂u                                       （切线刚度 = 内力雅可比的负值）

实现刻意与 cdsi/mechanics.py 结构不同：逐边 Python 循环 + 稠密矩阵，
不用 COO/稀疏/向量化 —— 两套代码路径共享的只有数学契约本身。
周期边界的 MIC 修正**不在**参考实现覆盖范围内（见 t2 报告 boundaries 字段）。

本模块的存在目的（plan1《全账号科研工程体系实施方案》§4.6 T3）：
上游实现与参考实现在同一黄金输入上逐项对比，模型身份分离、差异有报告。
"""

from __future__ import annotations

import numpy as np

REFERENCE_VERSION = "1.0.0"


def _q_vectors(net, nodes):
    """逐边单位方向向量 q_e（从 i 指向 j）。"""
    q = np.zeros((net.E, net.d))
    for e in range(net.E):
        i, j = int(net.edges[e, 0]), int(net.edges[e, 1])
        dx = nodes[j] - nodes[i]
        n = float(np.sqrt(dx @ dx))
        q[e] = dx / n if n > 0 else 0.0
    return q


def compatibility(net, nodes) -> np.ndarray:
    """B ∈ ℝ^{E×dN}：稠密、逐边构造。"""
    B = np.zeros((net.E, net.d * net.N))
    q = _q_vectors(net, nodes)
    for e in range(net.E):
        i, j = int(net.edges[e, 0]), int(net.edges[e, 1])
        d = net.d
        B[e, d * i:d * i + d] = -q[e]
        B[e, d * j:d * j + d] = +q[e]
    return B


def tensions(net, nodes) -> np.ndarray:
    """T_e = max(0, EA (ℓ − ℓ0)/ℓ0)，逐边。"""
    T = np.zeros(net.E)
    for e in range(net.E):
        i, j = int(net.edges[e, 0]), int(net.edges[e, 1])
        dx = nodes[j] - nodes[i]
        ell = float(np.sqrt(dx @ dx))
        T[e] = max(0.0, net.EA[e] * (ell - net.lengths0[e]) / net.lengths0[e])
    return T


def internal_forces(net, nodes) -> np.ndarray:
    """f ∈ ℝ^{dN}：f_i = Σ T_ij q_ij（正 = 向外拉节点，契约原文）。"""
    f = np.zeros(net.d * net.N)
    q = _q_vectors(net, nodes)
    T = tensions(net, nodes)
    for e in range(net.E):
        i, j = int(net.edges[e, 0]), int(net.edges[e, 1])
        d = net.d
        f[d * i:d * i + d] += T[e] * q[e]
        f[d * j:d * j + d] -= T[e] * q[e]
    return f


def material_stiffness(net, nodes) -> np.ndarray:
    """K_m = Bᵀ W B（稠密），W_e = EA_e/ℓ0_e，**位移位形下仅受拉杆计入**。

    独立推导依据：张力网络中松弛杆（T=0）的张力对位移导数为零，
    故其对切线的贡献必须为零；静止位形 ℓ=ℓ₀ 处 tension-only 不可微，
    按惯例取受拉侧单侧导数作参考线性化（全杆计入）。
    「独立」指代码路径与上游零共享，不指物理不同。
    """
    B = compatibility(net, nodes)
    w = (net.EA / net.lengths0).astype(float)
    if not np.array_equal(nodes, net.nodes):
        T = tensions(net, nodes)
        w = w * (T > 0.0)
    W = np.diag(w)
    return B.T @ W @ B


def tangent_stiffness_fd(net, nodes, eps: float = 1e-7) -> np.ndarray:
    """K = −∂f/∂u，中心差分。内力含 tension-only 的 max(0,·) 折点：
    差分跨折点时本参考值与光滑切线的偏差是参考方法自身的声明边界，
    黄金输入的位移幅度选择必须保证所有杆保持单侧（报告里逐例声明）。"""
    dN = net.d * net.N
    K = np.zeros((dN, dN))
    flat = nodes.ravel().copy()
    for k in range(dN):
        fp = flat.copy(); fp[k] += eps
        fm = flat.copy(); fm[k] -= eps
        f_plus = internal_forces(net, fp.reshape(nodes.shape))
        f_minus = internal_forces(net, fm.reshape(nodes.shape))
        K[:, k] = -(f_plus - f_minus) / (2 * eps)
    return K
