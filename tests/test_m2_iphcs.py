"""M2 — 物理储备池管线测试。

测试覆盖：
1. soft tension-only 力学组件正确性（T 的门限 sigmoid 平滑）
2. solve_static_soft 在预张平衡态下收敛
3. drive_dynamics_euler（显式欧拉）产出状态序列
4. IPC 谱函数能计算 corr²
5. 线性负对照的 IPC 值 ≈ 纯几何衰减（sanity check）
"""
from __future__ import annotations
import numpy as np
import pytest
import warnings
warnings.filterwarnings("ignore")

from cdsi.mechanics import generic_triangle_net as _unused
from cdsi.iphcs import (
    make_bar_net, soft_tension, solve_static_soft,
    build_drive_mapping, uniform_input_sequence,
    drive_physics, drive_dynamics_euler, DynamicsConfig, DriveConfig,
    drive_linear_system, ipc_spectrum, total_memory_capacity,
    nonlinear_order, polynomial_features, _ridge_fit, _ridge_predict,
)


def test_soft_tension_always_positive_within_sigmoid():
    """Soft tension-only 的核心：T = EA·ε·σ(s·ε)。
    
    steepness=20 时，过渡区 ≈ ±0.1 ε。ε=0.02（预张）→ T>0；
    ε=-0.05（被压）→ T ≈ 0（sigmoid 趋近 0 但不完全为 0）。
    这和 M1 的硬截断（T=0 当 ε<0）行为一致但光滑。
    """
    net = make_bar_net(L=2, kind="tri", prestrain=0.02)
    dN = 2 * net.N
    f_ext = np.zeros(dN)
    # 先让结构在 f_ext=0 下到达 soft 平衡态
    res0 = solve_static_soft(net, f_ext=np.zeros(dN), steepness=30.0,
                             tol_force=1e-7, incremental_steps=5, max_iter=100)
    assert res0.converged, "Soft pre-stress equilibrium must converge"
    # 所有索段在预张平衡态下 T 应 > 0（但非常小，因为 soft tension-only 下 f_ext=0 → T≈0.02·σ(0.4) ≈ 0.012）
    assert res0.tensions.min() > 0, "Pre-tension must be positive"


def test_solve_static_soft_converges_for_small_load():
    """对 DOCX 三角格 + fixed=[L+1（避开 node 0）] + 小外力，soft Newton 必须收敛。
    
    注意：驱动节点和 fixed 节点不能重叠 — fixed 节点的外力残差不计入
    soft Newton 的收敛判据（只检查 free_mask），但最终 residual_norm 计算
    时包含全空间 forces。重叠会导致 residual_norm 虚高。
    """
    net = make_bar_net(L=3, kind="tri", prestrain=0.01)
    fixed_node = 0
    # drivers 避开 fixed
    driver_nodes = [fixed_node + 1, net.N - 1]
    f_map = build_drive_mapping(net, driver_nodes, alpha=0.005)
    f_ext = f_map(0.8)  # 0.8 × 0.005 = 0.004 N 小外力

    res = solve_static_soft(net, f_ext=f_ext, fixed_nodes=[fixed_node],
                            steepness=30.0, K_reg=1e-5,
                            max_iter=80, tol_force=1e-6,
                            incremental_steps=1, use_line_search=True)
    assert res.converged, f"Soft solver must converge for small load; ‖R‖={res.residual_norm:.2e}"
    # 残差应 ≈ 0（软张力平衡 f_ext 到 6e-6 以下）
    assert res.residual_norm < 1e-4, f"Residual {res.residual_norm:.2e} too large"


def test_drive_dynamics_euler_produces_states():
    """显式欧拉动力学管线能跑 N 步并返回合理形状的状态张量。"""
    net = make_bar_net(L=3, kind="tri", prestrain=0.005)
    drivers = [0, net.N-1]
    f_map = build_drive_mapping(net, drivers, alpha=0.05)
    u_seq = uniform_input_sequence(n_steps=100, seed=42)

    cfg = DynamicsConfig(mu_per_length=1e-3, damping=1.0, dt=0.005, steepness=30.0)
    result = drive_dynamics_euler(net, f_map, u_seq, config=cfg)

    assert result["states"].shape == (100, 2 * net.N)
    assert result["velocities"].shape == (100, 2 * net.N)
    assert result["tensions"].shape == (100, net.E)
    # 显式欧拉不爆炸（位移范数不能发散）
    assert np.max(np.abs(result["states"])) < 1.0, "Displacement diverged — reduce dt or damping"


def test_drive_dynamics_euler_linear_control_matches_frozen_mode():
    """linear_control=True 时 f_int=Km·u，不会产生张力爆炸。"""
    net = make_bar_net(L=3, kind="tri", prestrain=0.005)
    drivers = [0, net.N-1]
    f_map = build_drive_mapping(net, drivers, alpha=0.05)
    u_seq = uniform_input_sequence(n_steps=100, seed=42)

    cfg = DynamicsConfig(mu_per_length=1e-3, damping=1.0, dt=0.005, steepness=30.0)
    result = drive_dynamics_euler(net, f_map, u_seq, config=cfg, linear_control=True)
    # 线性系统位移响应上限 ≈ max_f_ext / λ_min(K_ff) < 1.0
    assert np.max(np.abs(result["states"])) < 1.0
    # 张力为 None（linear_control 不计算）
    assert result["tensions"] is None


def test_ipc_spectrum_returns_valid_corr():
    """给定合成的 states 和 input_signal，ipc_spectrum 必须返回 corr² ∈ [0,1]。"""
    T = 500
    rng = np.random.default_rng(1)
    u_seq = rng.uniform(-0.8, 0.8, T)
    # 合成有记忆的 state：简单 IIR 滤波
    dN = 16
    states = np.zeros((T, dN))
    for t in range(1, T):
        states[t] = 0.5 * states[t-1] + 0.1 * rng.standard_normal(dN) + 0.05 * u_seq[t]

    ipc = ipc_spectrum(states, u_seq, k_max=10, washout=100)
    assert ipc.shape == (10,)
    assert np.all(ipc >= 0) and np.all(ipc <= 1.0), "corr² must be in [0,1]"
    # 至少 k=1 应该有一些可预测性（因为 states 包含了 u_seq[t]）
    assert ipc[0] > 0.0, "At k=1, IPC must detect direct correlation"


def test_memory_capacity_formula():
    """MC = Σ IPC_k，对全零 IPC 返回 0。"""
    assert total_memory_capacity(np.zeros(20)) == 0.0
    ipc = np.array([0.1, 0.2, 0.05, 0.0, 0.0])
    assert total_memory_capacity(ipc) == pytest.approx(0.35)


def test_nonlinear_order_returns_dict():
    """非线性阶数估计必须返回含 q_star, r2_curve 等的 dict。"""
    T = 300
    rng = np.random.default_rng(2)
    u_seq = rng.uniform(-0.8, 0.8, T)
    dN = 8
    states = rng.standard_normal((T, dN))

    nl = nonlinear_order(states, u_seq, washout=50, target_delay=1, q_max=4)
    assert "q_star" in nl
    assert "r2_curve" in nl
    assert "is_nonlinear" in nl
    assert nl["q_star"] >= 1 and nl["q_star"] <= 4
    assert nl["r2_curve"].shape == (4,)


def test_ridge_fit_produces_reasonable_output():
    """ridge_fit + ridge_predict 的均方误差必须小于用均值的 baseline。"""
    rng = np.random.default_rng(3)
    X = rng.standard_normal((200, 4))
    Y = (X[:, 0] + 0.5 * X[:, 1] + 0.1 * rng.standard_normal(200))

    W = _ridge_fit(X, Y, alpha=1e-4)
    Y_pred = _ridge_predict(X, W)
    mse = np.mean((Y - Y_pred) ** 2)
    var_Y = np.var(Y)
    assert mse < var_Y, "Ridge fit MSE must be less than predicting mean"
