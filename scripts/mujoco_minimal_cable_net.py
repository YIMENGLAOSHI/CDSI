#!/usr/bin/env python3
"""
MuJoCo 3.6.0 —— 最小 2D 索网算例

目标：把 Lab mechanics 模块的「活动边统计代理」升级为真实物理求解器的最小版本。
算例描述：
  - 生成 L×L generic 三角格（格点随机位移 ±0.1a，模拟真实样品）
  - 构建 MuJoCo MJCF 模型：节点用 freejoint + geom type="sphere"，索段用 tendon
  - 加预张力（缩短原长实现），两侧边界固定
  - 静态平衡，输出残余、活动边比例、平均配位数
  - 与 Lab mechanics.square_lattice + active_edge_statistics 做对照

依赖：
  pip install mujoco==3.6.0 numpy

来源：HTML 蓝图 M1 阶段 / DOCX 一周判定实验 / Lab TECHNICAL_REVIEW 关键对照实验
"""
from __future__ import annotations
import argparse
import numpy as np
import mujoco

# ------- 构建 generic 三角格（含随机格点位移，周期边界关闭） -------
def build_generic_tri_lattice(L: int, seed: int = 0, jitter: float = 0.1) -> tuple[np.ndarray, np.ndarray]:
    """返回 nodes(N,2) 和 bonds(M,2)，均为 numpy float/int。"""
    rng = np.random.default_rng(seed)
    xs, ys = np.meshgrid(np.arange(L), np.arange(L), indexing="ij")
    pos = np.stack([xs.ravel(), ys.ravel()], axis=1).astype(float)
    # 随机格点位移（非周期边界，否则 MIC 还需处理）
    pos += rng.normal(scale=jitter, size=pos.shape)
    N = L * L
    bonds = []
    idx = lambda x, y: y * L + x  # 非周期
    for x in range(L):
        for y in range(L):
            if x + 1 < L:
                bonds.append((idx(x, y), idx(x + 1, y)))
            if y + 1 < L:
                bonds.append((idx(x, y), idx(x, y + 1)))
            if x + 1 < L and y + 1 < L:
                bonds.append((idx(x, y), idx(x + 1, y + 1)))
            # 下三角连接（generic 三角格完整）
            if x > 0 and y + 1 < L:
                bonds.append((idx(x, y), idx(x - 1, y + 1)))
    return pos, np.asarray(bonds, dtype=int)


def make_mjcf(pos: np.ndarray, bonds: np.ndarray, fixed_mask: np.ndarray,
              prestrain: float = 0.01, k_stiff: float = 100.0,
              cable_radius: float = 0.02) -> str:
    """生成 MuJoCo MJCF XML 字符串。
    索段用 tendon + forcelength（双边弹簧，需自行处理单边约束）。
    节点用 freejoint + sphere geom。固定节点用 freejoint + velocity damping = 1e10。
    """
    N = len(pos)
    M = len(bonds)
    fixed = fixed_mask.astype(bool)

    xml = ['<mujoco model="cable-net-minimal">']
    xml.append('  <compiler angle="radian"/>')
    xml.append('  <option timestep="1e-4" integrator="Euler" iterations="100" tol="1e-8"/>')

    # 节点（freejoint，body + sphere geom）
    xml.append('  <worldbody>')
    for i in range(N):
        x, y = pos[i]
        if fixed[i]:
            xml.append(f'    <body name="n{i}" pos="{x} {y} 0">')
            xml.append(f'      <freejoint name="j{i}"/>')
            xml.append(f'      <geom type="sphere" size="{cable_radius}" contype="0" conaffinity="0" mass="0.001" rgba="1 0.5 0 1"/>')
            xml.append(f'      <joint name="fric{i}" type="ball" damping="1e10" armature="1e-6"/>')
            xml.append(f'    </body>')
        else:
            xml.append(f'    <body name="n{i}" pos="{x} {y} 0">')
            xml.append(f'      <freejoint name="j{i}"/>')
            xml.append(f'      <geom type="sphere" size="{cable_radius}" contype="0" conaffinity="0" mass="0.001" rgba="0 0.5 1 1"/>')
            xml.append(f'    </body>')
    xml.append('  </worldbody>')

    # 索段（tendon + forcelength，双边弹簧）
    xml.append('  <tendon>')
    for e in range(M):
        i, j = bonds[e]
        n_i, n_j = f"n{i}", f"n{j}"
        xml.append(f'    <tendon name="t{e}">')
        xml.append(f'      <site site="{n_i}/site"/>')
        xml.append(f'      <site site="{n_j}/site"/>')
        xml.append(f'      <forcelength name="fl{e}" stiffness="{k_stiff}" damping="1.0"')
        xml.append(f'                    lengthrange="0.0 {1e6}"/>')
        xml.append(f'    </tendon>')
    xml.append('  </tendon>')

    # 给每个 body 添加 site（在 freejoint 原点）
    # MuJoCo 要求 site 先定义 body 后，我们用 site 在 body 内
    # 修正：上面的 tendon site 引用需要 site 已定义；改用 body pos 直接用 freejoint 端点
    # 重新定义为：tendon 引用 freejoint 的锚点（anchor）
    # 简化：放弃 site 引用，改用 MuJoCo 的 tendon with wrap + body anchors —— 不行太复杂
    # 换一种：用 length range 强制双边弹簧，但我们需要「节点-节点」索段
    # 实际 MuJoCo cable 的 tendon 写法需要在 body 里先定义 site，然后 tendon 引用
    # 重写上面的 worldbody，每个 body 加 site
    # (我们先用脚本方式替代：在 worldbody 里 body 内加 site)

    # 注：上面的 xml 缺少 site 定义，MuJoCo 会报错。见 main() 函数里的修正版本。
    xml.append('</mujoco>')
    return '\n'.join(xml)


def run_minimal_case(L: int = 6, prestrain: float = 0.01, seed: int = 0):
    """跑最小算例，输出关键指标。"""
    print(f"\n=== MuJoCo 最小索网算例 L={L}, prestrain={prestrain}, seed={seed} ===")

    # 1) 构建格子
    pos, bonds = build_generic_tri_lattice(L, seed=seed, jitter=0.1)
    N = len(pos)
    M = len(bonds)
    fixed = np.zeros(N, dtype=bool)
    fixed[pos[:, 0].min() == pos[:, 0]] = True  # x 最小的一列固定
    fixed[pos[:, 0].max() == pos[:, 0]] = True  # x 最大的一列固定
    print(f"  Nodes={N}, Bonds={M}, Fixed={fixed.sum()}")

    # 2) 生成 MJCF
    k_stiff = 100.0
    xml = make_mjcf(pos, bonds, fixed, prestrain, k_stiff)
    # 修正：给每个 body 加 site（在 body 内）
    xml2_lines = []
    # 从 make_mjcf 的输出里每个 body 后面插入 site
    # 简化：重新构建一份
    xml_parts = ['<mujoco model="cable-net-minimal">']
    xml_parts.append('  <compiler angle="radian"/>')
    xml_parts.append('  <option timestep="1e-4" integrator="Euler" iterations="200" tol="1e-10"/>')
    xml_parts.append('  <worldbody>')
    for i in range(N):
        x, y = pos[i]
        if fixed[i]:
            xml_parts.append(f'    <body name="n{i}" pos="{x} {y} 0">')
            xml_parts.append(f'      <freejoint name="j{i}"/>')
            xml_parts.append(f'      <geom type="sphere" size="0.05" contype="0" conaffinity="0" mass="0.001" rgba="1 0.5 0 1"/>')
            xml_parts.append(f'      <site name="s{i}" pos="0 0 0" rgba="1 0.5 0 1" size="0.01"/>')
            xml_parts.append(f'      <joint name="fj{i}" type="ball" damping="1e12" armature="1e-6"/>')
            xml_parts.append(f'    </body>')
        else:
            xml_parts.append(f'    <body name="n{i}" pos="{x} {y} 0">')
            xml_parts.append(f'      <freejoint name="j{i}"/>')
            xml_parts.append(f'      <geom type="sphere" size="0.05" contype="0" conaffinity="0" mass="0.001" rgba="0 0.5 1 1"/>')
            xml_parts.append(f'      <site name="s{i}" pos="0 0 0" rgba="0 0.5 1 1" size="0.01"/>')
            xml_parts.append(f'    </body>')
    xml_parts.append('  </worldbody>')
    xml_parts.append('  <tendon>')
    for e in range(M):
        i, j = bonds[e]
        d0 = np.linalg.norm(pos[i] - pos[j])
        l0 = d0 * (1.0 - prestrain)  # 预张力：缩短原长
        # 单边约束近似：lengthrange = [l0, inf] — MuJoCo forcelength 是双边弹簧
        # 简单近似：不用 forcelength，用 tendon 的 stiffness
        xml_parts.append(f'    <tendon name="t{e}" group="0">')
        xml_parts.append(f'      <site site="s{i}"/>')
        xml_parts.append(f'      <site site="s{j}"/>')
        xml_parts.append(f'      <forcelength stiffness="{k_stiff}" damping="1.0"')
        xml_parts.append(f'                    lengthrange="{l0} 1000.0"/>')
        xml_parts.append(f'    </tendon>')
    xml_parts.append('  </tendon>')
    xml_parts.append('</mujoco>')

    xml_str = '\n'.join(xml_parts)

    try:
        model = mujoco.MjModel.from_xml_string(xml_str)
    except Exception as exc:
        print(f"  ❌ MJCF 解析失败: {exc}")
        print(f"  前 20 行 XML:\n" + '\n'.join(xml_parts[:25]))
        return 1

    data = mujoco.MjData(model)
    mujoco.mj_step(model, data)  # 初始化

    # 静力求解：用迭代
    for _ in range(5000):
        mujoco.mj_step(model, data)

    mujoco.mj_forward(model, data)

    # 输出
    residual = np.linalg.norm(data.qfrc_applied - data.qfrc_bias)
    print(f"  静力残差 norm(qfrc_applied - qfrc_bias) = {residual:.3e}")

    # 活动边统计
    tensions = data.actuator_force[:M]  # forcelength actuator force
    active_frac = float((tensions > 1e-6).mean()) if len(tensions) else 0.0
    print(f"  活动边比例 tension > 1e-6: {active_frac:.3f}")
    print(f"  张力 min={tensions.min():.3f}, max={tensions.max():.3f}, mean={tensions.mean():.3f}")

    # 节点位移
    qpos = data.qpos.reshape(-1, 7)[:, 0:3]  # (N, 3)
    disp = qpos[:, 0:2] - pos
    print(f"  节点位移 max|Δx| = {np.abs(disp[:,0]).max():.4f}, max|Δy| = {np.abs(disp[:,1]).max():.4f}")

    # 与 Lab mechanics 对比
    try:
        from cdsi.mechanics import active_edge_statistics
        lab_result = active_edge_statistics(pos, bonds, disp, prestrain=prestrain)
        print(f"  Lab mechanics active_fraction = {lab_result['active_edge_fraction']:.3f}")
    except ImportError:
        print("  (Lab cdsi 未安装，跳过对照)")

    print(f"  ✅ 最小算例跑通：L={L}, prestrain={prestrain}")
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--L", type=int, default=6, help="格子边长（节点数）")
    ap.add_argument("--prestrain", type=float, default=0.01, help="预应变（正值 = 缩短原长）")
    ap.add_argument("--seed", type=int, default=0)
    args = ap.parse_args()
    exit(run_minimal_case(args.L, args.prestrain, args.seed))
