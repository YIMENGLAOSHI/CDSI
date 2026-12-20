# 03 Simulation & Discovery — 占位

## 本部分负责

物理仿真、复杂系统、拓扑优化、智能体实验、自动搜索。

## 当前状态

**partial** — 已有：
- `scripts/verify_fractal_net.py` — 纯 NumPy 数值复算 + MIC 修复验证（运行正确）
- `scripts/mujoco_minimal_cable_net.py` — MuJoCo 3.6.0 最小索网算例（骨架已写，需验证 MJCF 语法）
- `external/reservoirpy/` — ReservoirPy v0.4.3 储备池基线（已克隆，import OK）
- 草稿代码（DOCX cable-net-ai/ 中的 experiment_a/b/c）— 已知缺陷（单边约束缺失、MIC 缺失、cycle_rank≠b₁），不直接使用

## 需要实现

- MuJoCo / FEniCS / gmsh 完整力学求解器（单边约束、接触、摩擦、损伤）
- generic 三角格键稀释的刚性渗流曲线（MIC 已修，样本数与 target rank 待调）
- 逆设计搜索流程（生成候选 → Pebble Game 筛选 → FEM 验证 → 疲劳代理 → Top-N 保留）
- SINDy / 符号回归提取有效标度律（近临界 G(T)、ξ(T) 的幂律）

## 已安装的仿真软件

| 软件 | 版本 | 安装位置 | 状态 |
|------|------|---------|------|
| MuJoCo | 3.6.0 | sim-test venv | wheel 直接可装，无需 root |
| gmsh | 4.15.2 | sim-test venv | 缺失系统 libGLU.so.1（apt 需 root 权限）|
| NumPy | 2.5.3 | 系统 | 可用 |
| SciPy | 1.18.0 | 系统 | 可用 |

## 未安装 / 需后续处理

| 软件 | 原因 | 替代方案 |
|------|------|---------|
| FEniCS / FEniCSx | Python 3.13 无 wheel；apt 需 root | 用 MuJoCo + 自编弹簧格点求解器 |
| OpenFOAM | 同上 | — |
| LAMMPS | 同上 | — |
| OpenSees | 同上 | — |
| SOFA | 同上 | — |

## 关联文档

- `docs/CRITICAL_CONCLUSIONS.md` D 类未解问题（D7/D10 为本部分 M1 验收硬门槛）
- `docs/ROADMAP.md` M1 阶段
