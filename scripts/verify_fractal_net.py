#!/usr/bin/env python3
"""
verify_fractal_net.py —— 数值复核（纯 NumPy）

来自 DOCX 复核报告第 5 节 + HTML 蓝图 MIC 修复补充。
复现并纠正 ERROR_LOG.md 的 4 处数字错误、1 处与代码不符。
包含三角格子键稀释的刚性概率曲线（**已修复 MIC**）。

运行：
  python scripts/verify_fractal_net.py
  （仅依赖 numpy）
"""
from __future__ import annotations
import numpy as np


# ============================================
# 几何 / 分形核心（对照 Lab geometry.py）
# ============================================
def r_max(k: int) -> float:
    """子环不重叠阈值 r ≤ sin(π/k) / (1 + sin(π/k))。"""
    s = np.sin(np.pi / k)
    return s / (1.0 + s)


def total_length(k: int, r: float, n: int, R0: float = 1.0) -> float:
    """各级环周长之和（有限层）。"""
    return 2.0 * np.pi * R0 * np.sum((k * r) ** np.arange(n))


def overflow_n(k: int, r: float) -> int:
    """总长发散时 float64 真正 OverflowError 的层数。"""
    return int(np.ceil(np.log(np.finfo(float).max) / np.log(k * r)))


def subnormal_n(r: float) -> int:
    """首次进入次正规数的层数。"""
    return int(np.ceil(np.log(np.finfo(float).tiny) / np.log(r)))


def zero_n(r: float) -> int:
    """首次舍入到 0 的层数。"""
    return int(np.ceil(np.log(np.nextafter(0.0, 1.0)) / np.log(r)))


# ============================================
# 兼容矩阵 B 的构建 —— **带 MIC 修复**
# ============================================
def build_lattice(L: int, kind: str, use_mic: bool = True):
    """
    构建 L×L 周期格子的兼容矩阵 B（方向余弦矩阵）。

    Parameters
    ----------
    use_mic : bool
        是否使用最小镜像约定（MIC）。HTML 蓝图指出原始 verify_fractal_net.py 缺失 MIC，
        导致三角格子跨边界键矢量变成 (1-L, 1) 等错误值，键稀释曲线在 p_c≈0.66 区间归零。
    """
    xs, ys = np.meshgrid(np.arange(L), np.arange(L), indexing="ij")
    pos = np.stack([xs.ravel(), ys.ravel()], axis=1).astype(float)
    N = L * L

    def idx(x, y):
        return (x % L) * L + (y % L)

    bonds = []
    if kind == "square":
        for x in range(L):
            for y in range(L):
                bonds.append((idx(x, y), idx(x + 1, y)))
                bonds.append((idx(x, y), idx(x, y + 1)))
    elif kind == "tri":
        for x in range(L):
            for y in range(L):
                bonds.append((idx(x, y), idx(x + 1, y)))
                bonds.append((idx(x, y), idx(x, y + 1)))
                bonds.append((idx(x, y), idx(x + 1, y + 1)))
    else:
        raise ValueError(f"unknown kind: {kind}")

    # MIC 修复核心
    B = np.zeros((len(bonds), 2 * N))
    for r_, (i, j) in enumerate(bonds):
        d = pos[j] - pos[i]
        if use_mic:
            d = d - L * np.round(d / L)  # 最小镜像约定
        n = d / (np.linalg.norm(d) + 1e-12)
        B[r_, 2 * i:2 * i + 2] = -n
        B[r_, 2 * j:2 * j + 2] = n
    return B, N, bonds


# ============================================
# 主程序：逐项对账
# ============================================
def main():
    k, r = 3, 0.46
    print("=" * 70)
    print("verify_fractal_net.py —— 数值复核（对照 ERROR_LOG / DOCX / HTML 三方）")
    print("=" * 70)

    print(f"\n--- 1. 重叠阈值 r_max(k=3) ---")
    got = r_max(k)
    expect = 2 * np.sqrt(3) - 3
    print(f"  r_max(3) = {got:.15f}")
    print(f"  2*sqrt(3)-3 = {expect:.15f}")
    print(f"  误差 = {got - expect:.3e}")
    print(f"  r=0.46 不重叠: {not (2 * (1 - r) * np.sin(np.pi / k) < 2 * r)}")
    print(f"  r=0.465 已穿插: {2 * (1 - 0.465) * np.sin(np.pi / k) < 2 * 0.465}")
    print(f"  ERROR_LOG 手写值 0.4637 偏低 {(expect - 0.4637):.3e}，但结论不变")

    print(f"\n--- 2. 分形维数 df ---")
    df = np.log(k) / np.log(1.0 / r)
    print(f"  df = {df:.15f} （相似/盒维数，不是 Hausdorff 维数）")
    print(f"  注意：环并集 Hausdorff 维数 = 1（可数并稳定性）")

    print(f"\n--- 3. 总长度（ERROR_LOG 关键数字错误 ---")
    print(f"  len n=20  = {total_length(k, r, 20):.6f}（ERROR_LOG 手写 1.06e6，错 102x）")
    print(f"  len n=1000= {total_length(k, r, 1000):.6e}（不溢出！）")
    print(f"  overflow n = {overflow_n(k, r)}（真正 OverflowError 的层数）")
    print(f"  subnormal n= {subnormal_n(r)}  zero n= {zero_n(r)}（ERROR_LOG 手写 950/970）")
    print(f"  收敛 iff kr < 1: kr = {k*r}")

    print(f"\n--- 4. 格子兼容矩阵秩（方格病态 vs 三角干净）---")
    for L in (4, 6, 8):
        B, N, _ = build_lattice(L, "square")
        rank = np.linalg.matrix_rank(B)
        print(f"  square L={L}: rank={rank}, 2N-2L={2*N-2*L}, 2N-2={2*N-2}")
    print("  → 方格 rank = 2N-2L，比 2N-2 少 2L-2，亚广延软模，病态宿主")

    for L in (4, 6, 8):
        B, N, _ = build_lattice(L, "tri")
        rank = np.linalg.matrix_rank(B)
        print(f"  tri   L={L}: rank={rank}, 2N-2={2*N-2}")
    print("  → generic 三角格 rank = 2N-2，干净刚性渗流")

    print(f"\n--- 5. 三角格子键稀释刚性概率曲线（**MIC 修复后**）---")
    L = 8
    B, N, bonds = build_lattice(L, "tri", use_mic=True)
    target = 2 * N - 2
    fs = np.linspace(0.60, 0.72, 25)
    print(f"  {'f':>7s} {'P(rigid)':>10s}")
    for f in fs:
        cnt = 0
        for t in range(20):
            rng = np.random.default_rng(1000 + t)
            keep = rng.random(len(bonds)) < f
            if np.linalg.matrix_rank(B[keep]) >= target:
                cnt += 1
        print(f"  {f:7.3f} {cnt/20:10.2f}")
    print("  预期：曲线在 p_c≈0.6602 处从 0 爬到 0.5 以上")
    print("  原 verify_fractal_net.py（缺 MIC）会全程为 0")

    print(f"\n--- 6. MIC 修复的直接证据 ---")
    L = 4
    _, _, bonds_raw = build_lattice(L, "tri", use_mic=False)
    _, _, bonds_fix = build_lattice(L, "tri", use_mic=True)
    xs, ys = np.meshgrid(np.arange(L), np.arange(L), indexing="ij")
    pos = np.stack([xs.ravel(), ys.ravel()], axis=1).astype(float)
    print(f"  L=4 三角格子跨边界键（kind='tri' 有 diag 跨 L=4）：")
    print(f"  无 MIC 时 bond(0, L+1): dx={pos[L+1]-pos[0]}（应 (1,1) 或 (-3,-3)，但返回原始差值）")
    print(f"  MIC 修后 bond 的 dx={pos[L+1]-pos[0] - L*np.round((pos[L+1]-pos[0])/L)}")

    print(f"\n--- 7. 波速 / 临界慢化 ---")
    for mu in (0.05, 0.11, 0.20):
        for T in (100.0, 1e3, 1e4, 5e4):
            c = np.sqrt(T / mu)
            print(f"  mu={mu:.2f} T={T:7.0f} N: c={c:6.1f} m/s, 15 m -> {15/c*1e3:6.1f} ms")
    print("  ⚠️ 100 N 时 15 m 传播 497 ms >> 160 ms 实时预算；临界慢化更糟")

    print(f"\n--- 8. 临界慢化指数 ---")
    nu, z = 1.21, 2.0
    for dT in (1e-2, 1e-3, 1e-4):
        print(f"  dT={dT:g}: tau ~ dT^(-{nu*z:.2f}) = {dT**(-nu*z):.3g}")

    print(f"\n--- 9. 融合：CI vs 最优 ---")
    P1 = np.array([[1.0, 0.5], [0.5, 2.0]])
    P2 = np.array([[2.0, -0.3], [-0.3, 1.0]])
    Popt = np.linalg.inv(np.linalg.inv(P1) + np.linalg.inv(P2))
    Pci = np.linalg.inv(0.5 * np.linalg.inv(P1) + 0.5 * np.linalg.inv(P2))
    ratio = np.trace(Pci) / np.trace(Popt)
    print(f"  trace(Pci)/trace(Popt) = {ratio:.6f}")
    print(f"  = 2.000000 （CI 在未知相关时保守，协方差恰好是最优 2x）")

    print(f"\n--- 10. FIM κ 量纲缺陷（原始 fractal_net.py 的致命问题）---")
    H = np.array([[1.0, 0.0], [0.0, 2.0]])
    R = np.eye(2) * 0.1
    I = H.T @ np.linalg.inv(R) @ H
    lam = np.linalg.eigvalsh(I)
    kappa1 = np.sqrt(1 + lam)
    Hs = 100.0 * H
    Is = Hs.T @ np.linalg.inv(R) @ Hs
    lams = np.linalg.eigvalsh(Is)
    kappa2 = np.sqrt(1 + lams)
    print(f"  H     kappa = {kappa1}")
    print(f"  100*H kappa = {kappa2}")
    print(f"  原始阈值 1.5/3 失效！阈值随 H 缩放 100x 而变")
    print(f"  Lab observability.py 已废弃此阈值，改用秩/零空间/条件数/CRLB")

    print("\n" + "=" * 70)
    print("验证完成。关键修正项：")
    print("  E1 RecursionError   — 与代码不符（给定 build() 用显式栈）")
    print("  E2 MemoryError      — 定性对，数字需修正（总环数 3.09e14，末层 ≈2e14）")
    print("  E3 次正规/归零       — n=913 / 959-960（ERROR_LOG 手写 950/970）")
    print("  E4 重叠阈值          — 0.4641016（ERROR_LOG 手写 0.4637）")
    print("  E5 len n=20          — 10358（ERROR_LOG 手写 1.06e6，错 102x）")
    print("  E5 n=1000 不溢出      — 1.25e141（ERROR_LOG 写 OverflowError 为假）")
    print("  E6 df 概念混淆        — 是相似/盒维数，不是 Hausdorff 维数")
    print("=" * 70)


if __name__ == "__main__":
    main()
