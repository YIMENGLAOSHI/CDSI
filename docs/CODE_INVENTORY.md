# 已有成果与代码盘点

盘点四份材料（CDSI-Lab-0.1.0.zip、柔性索网数值复核 HTML、无标题文档 DOCX、柔性索网与分形临界结构完整打包 zip）的代码资产，按来源分层整理。

## 层级 0：原始讨论脚本（无运行时，手工推演）

### fractal_net.py（来自「柔性索网与分形临界结构」zip）

- 位置：`external/legacy/fractal_net.py`（归档）
- 性质：可运行规格，作者无运行时，按手工推演记录预期错误
- 函数：
  - `build(n_levels, k=3, r=0.46, R0=1.0)` — 迭代构建分形环层级
  - `overlap(k, r)` — 子环重叠判据（局部同父节点检查）
  - `total_length(k, r, n, R0=1.0)` — 总长几何级数求和
  - `measure_df(k, r, n)` — 拟合分形维数
  - `fisher_information(H_list, R_inv_list)` — FIM 骨架
  - `observability_indices(I)` — κ=√(1+λ) 量纲缺陷版本

### ERROR_LOG.md（同目录）

- 手工推演的 6 条错误日志（E1–E6），含**4 处数字错误、1 处与代码不符**
- 详见 `CRITICAL_CONCLUSIONS.md` 的冲突条目

### 对话存档 DOCX（同 zip）

- 记录从「网系回收 → 双环三孔 → 无限递归分形 → 刚性渗流临界 → 物理储备池」的讨论脉络
- 含核心论文引用与实验设计草案

## 层级 1：复核脚本（DOCX 文档内嵌代码）

DOCX 复核报告内嵌两套代码块：

### verify_fractal_net.py（数值复算，纯 NumPy）

- 功能：对 fractal_net.py 所有可算量做解析复算，纠正 ERROR_LOG 中所有数字错误
- 关键发现：
  - `r_max(3) = 2√3−3 = 0.4641016`（ERROR_LOG 写 0.4637，偏低 4e−4）
  - `len(n=20) = 1.036e4`（ERROR_LOG 写 1.06e6，错 102 倍）
  - `n=1000` 不溢出（约 1.25e141，真正溢出在 n≈2204）
  - `overflow_n / subnormal_n / zero_n` 函数统一量化浮点边界
  - `build_lattice(L, kind)` 构建周期格子的兼容矩阵 B
  - 三角格子键稀释的刚性概率曲线（HTML 进一步发现原脚本缺失 MIC）

### cable-net-ai/（DOCX 附录，外部依赖 torch / sklearn / scipy）

| 文件 | 功能 | 依赖 |
|------|------|------|
| `common.py` | 共用数据结构 `SensorBundle`、`build_lattice`、`simulate_lattice` | numpy |
| `verify_fractal_net.py` | 同层级 1 上面的脚本 | numpy |
| `experiment_a_gnn_surrogate.py` | GNN 代理训练（MPLayer + physics_loss） | numpy, torch |
| `experiment_b_reservoir.py` | 合成储备池（自定义 Reservoir + Ridge） | numpy, sklearn |
| `experiment_c_inverse_design.py` | 拓扑逆设计（图生成 + FEM 筛选） | numpy, scipy |

**⚠️ 关键缺陷（HTML 实测）**：
1. `simulate_lattice` 缺失 `T = k*(l − l0)` 的 `max(0, T)` 单边裁剪 → 7.55% 负张力
2. 固定边界 `fixed = pos[:, 0] == 0` 与周期环绕键混用 → 23/108 条跨边界键异常长
3. `experiment_a` 总长守恒损失 `((l.sum() − l0.sum())**2).mean()` → 键伸长 +20% + 另一键松弛 −20% 时损失为 0（逐键版应为 0.03）
4. `experiment_c` 用图论 cycle_rank 代替曲面 b₁，面积低估 19%
5. HTML 补充：`verify_fractal_net.py` 的 `build_lattice` 缺失 MIC，三角格子键稀释曲线在 p_c≈0.66 区间归零（秩永远缺 1）

## 层级 2：CDSI-Lab 0.1.0（当前仓库骨架）

- 位置：本仓库根目录
- 性质：**研究原型**，明确标注「not validated physical hardware」
- Python：`pip install -e ".[dev]"`；测试 9 passed
- 模块清单：

| 模块 | 功能 | 代码 |
|------|------|------|
| `cdsi.geometry` | 有限分形环层级、`ring_count` O(1) 解析计数、`total_boundary_length` 稳定有限几何级数、`sibling_overlap` 同父节点局部检查、`iter_rings` 显式栈 + `max_rings` 爆炸防护 | geometry.py |
| `cdsi.observability` | 数值防御型 FIM + `observability_report`（秩、零空间、条件数、CRLB）；**已废弃原始 κ 阈值** | observability.py |
| `cdsi.mechanics` | `square_lattice` / `active_edge_statistics` 单边弹簧格点活动边统计代理；**明确说明不是完整力学求解器** | mechanics.py |
| `cdsi.reservoir` | `LeakyReservoir` 软件代理 + `ridge_fit` 岭回归读出 + `delayed_copy_benchmark` NRMSE | reservoir.py |
| `cdsi.experiment` | `prestrain_sweep` 预张力参数扫描骨架 | experiment.py |

### 对原始代码的关键修正（Lab README 明确列出）

1. `build()` 指数增长由 `max_rings` 预算保护
2. `total_boundary_length` 使用稳定有限几何级数（np.expm1）
3. `overlap()` 重命名为 `sibling_overlap`，避免冒充全局合法性
4. `measure_df()` 直接计算解析值（不再拟合）
5. FIM 移除量纲有问题的 κ 阈值，改为秩/零空间/条件数/CRLB
6. 机械活动边统计**只是代理**，不宣称刚性渗流/Maxwell 临界点已被证明

### Lab 内置文档（已合并入本仓库 docs/）

| 原位置 | 内容 |
|--------|------|
| `docs/LITERATURE.md` | 9 篇外部综述与刚性渗流经典文献 |
| `docs/TECHNICAL_REVIEW.md` | 理论重构：必须纠正的 7 个概念跳跃、推荐理论架构、可证伪假设、关键对照实验 |
| `docs/RESEARCH_ROADMAP.md` | M0–M5 路线图与验收门槛 |
| `PROJECT_STATUS.json` | 当前状态快照 |

## 层级 3：HTML 蓝图报告（补充的 5 处代码审计发现）

HTML 蓝图补充了对 DOCX `verify_fractal_net.py` 的**实测数值复核**（直接执行 Python），以及对 DOCX `cable-net-ai/` 草稿代码的 5 项隐藏物理缺陷审计（列于上）。额外新增：
- MIC 缺失如何毁掉三角格子键稀释曲线（含 SVG 对比图）
- 预张力双旋钮与 15m 波速延迟瓶颈（100 N 时 497.5 ms 超出 160 ms 实时预算 3.1×）
- AI × 物理索网五大突破方向（LCP-GNN、MNN、SINDy 主动贝叶斯、生成式逆设计 + Pebble Game 硬过滤、自动驾驶实验室）
- 90 / 180 天演进路线与风险矩阵

## 层级 4：外部开源依赖（已克隆）

| 项目 | 版本 | 路径 | 用途 |
|------|------|------|------|
| ReservoirPy | v0.4.3 | `/tmp/reservoirpy`，待并入 `external/` | 成熟的 ESN 实现，储备池对接目标 |

## 仓库外、材料中引用但未克隆的关键项目

| 项目 | 性质 | 来源 |
|------|------|------|
| OpenPRC | Physics-to-Task 物理储备池评估框架（2026 arXiv）| WebSearch 发现 |
| OpenReservoirComputing (ORC) | JAX/Equinox 储备池（2026 arXiv）| WebSearch 发现 |
| Pebble Game 实现 | Jacobs & Thorpe 2D 刚性渗流判定 | HTML 蓝图依赖 |

## 清单汇总

- **可运行代码行数（Lab）**：geometry.py ~100、observability.py ~60、mechanics.py ~60、reservoir.py ~65、experiment.py ~17 → 合计约 300 行纯 NumPy
- **测试覆盖率**：9 个单元测试，涵盖 geometry、mechanics、observability、reservoir
- **依赖**：NumPy（必需）、pytest（开发）
- **真实物理求解器**：尚未接入；详见 `/workspace/CDSI/docs/CRITICAL_CONCLUSIONS.md` M1 阶段
