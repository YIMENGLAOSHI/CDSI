# CDSI 猜想论文合集（2026-12-20）

## 两个版本

| 版本 | 目录 | 读者设定 | 结构 |
|---|---|---|---|
| 技术版 | `papers/`（本目录） | 已熟悉本项目术语与形式化工具 | 对象定义 / 已有结果与卡点 / 猜想陈述 / 可证伪判据 / 需要补的量 / 被推翻意味着什么 / 限制 |
| 导读版 | [`papers/physics/`](physics/README.md) | 物理学出身、未读过本项目、不知形式化证明为何物 | 物理图像 / 可测量与已有观测 / 中文猜想 / 数学表述 / 怎么检验 / 成立与否的意义 / 术语表 |

两版是同一批猜想的两种写法，编号一一对应：G1–G6、A1–A7。技术版给判据与文献锚点，导读版给物理直觉与实验尺寸；**结论与阈值以技术版为准**，导读版是入口。

13 篇猜想论文，分三批写成并合并入 `YIMENGLAOSHI/CDSI` 的 `main`。每篇固定七节，顺序不可换：

1. 对象定义（数学对象给载体与结构）
2. 已有结果与卡点（文献给 DOI；未核验标“未核实”）
3. 猜想陈述（一句话可复述 + 量词与条件）
4. 可证伪判据（观测量、阈值、样本与尺度、最便宜早停）
5. 需要补的量（数据与算力，标明现有/新做）
6. 被推翻意味着什么（猜想错还是口径错）
7. 限制与不适用范围

证据标记：`[F]` 已证事实；`[L]` 文献值（✔ 本轮核验，≈ 未核验）；`[C]` 可计算量；`[P]` 纯猜想。

## 一句话猜想与判据

| 编号 | 标题 | 一句话猜想 | 核心判据 | 状态 |
|---|---|---|---|---|
| G1 | 零模到第一类/第二类约束的映射 φ | 边界零模对应第一类约束、内部零模对应第二类，且分解与基无关 | `(dim F, dim S, rank Δ) = (N_B, N_I, N_I)`，基变换后不变 | 未验证 |
| G2 | 约束代数的构造 | 第一类约束生成的代数维数等于边界零模数，结构常数为整数 | `dim A_C = N_B`；闭合残差 `<10^{-12}`；结构常数与整数差 `<10^{-9}` | 未验证 |
| G3 | 粗粒化算子 `R_b` 的态射定义 | `R_b` 是 `Lay` 的函子；等度划分下半群精确，非等度误差 `O(1/L)` | 函子性残差为零；非等度误差随 `L` 衰减，`L=5` 外推 `<1%` | 未验证 |
| G4 | 上临界维数 `d_u` 的泛函定义 | 临界分形索网的谱维数双极限等于 2，偏差按 `1/ln` 衰减 | 平台 `≥1` 数量级；`abs(d_u−2)≤0.1`；`1/ln L` 拟合 `R²≥0.9` | 未验证 |
| G5 | 对数系数 `c_pred` | 存在 `c_pred = f(d_u, A)`，对三类模型相对误差 ≤5% | 三个模型的 `1/ln` 系数与 `c_pred` 相对误差 ≤5% | 未验证 |
| G6 | 归一化振幅 `A` | `A` 是网络不变量，规模与边界变化下 `CV≤5%` | 3 规模×2 边界，`CV(A)≤5%`，且 `A` 与 `c` 可独立测 | 未验证 |
| A1 | 四模块 41 定理可编译性 | 固定 Lean/mathlib 后 41/41 编译，4 条本地 axiom 不进入依赖 | `lake build` 退出码 0；`#print axioms` 无本地 axiom | 未验证 |
| A2 | 3.91% 证明率是否夹带千禧年公理 | 手工语料不依赖 6 条千禧年 axiom 的比例可被定量界住 | 依赖比例 `=0` 才维持口径；`>5%` 则证明率重报 | 未验证 |
| A3 | 全库 22,453 个 lean 的编译率 | 固定工具链后全库可编译率 ≥90% | `lake build` 成功文件数/22,453 | 未验证 |
| A4 | `1/ln(1/t)` 振幅度规稳健性 | 振幅在三种度规下相对差 ≤10%、拟合误差 ≤5% | 2D Ising + 平均场复算 | 未验证 |
| A5 | CNF 与 MERA 因果锥拟等距常数 | 存在拟等距映射，常数 `K≤2` 且不随层数增长 | 距离比上确界 `K≤2`，5 层×2 分支度 | 未验证 |
| A6 | 层间压缩半群性 | `R_b∘R_b' = R_bb'`，可观测量漂移 <1% | 半群误差 <1%，3–5 层 | 未验证 |
| A7 | min-cut 熵界零 sorry 形式化 | `S(A) ≤ \|∂cut A\|·log χ` 可在 Lean 中零 sorry、零本地 axiom 证明 | 编译通过；`#print axioms` 仅标准公理 | 未验证 |

“未验证”是统一口径：本机没有 Lean 工具链，也没有跑完 G/A 系列的全部数值，所有判据均为**设计**，不是**结果**。

## 分组

- 接口缺口（`docs/interface_construction.md` 第 5 节）：G1 `φ`、G2 约束代数、G3 `R_b` 的态射、G4 `d_u` 泛函、G5 `c_pred`、G6 `A`。
- TOE-SYLVA 未完成项（`docs/toe_repo_reading.md` 的 H/V 与 E1–E10 审计）：A1 可编译性、A2 千禧年公理、A3 全库编译率、A4 度规稳健性、A5 因果锥、A6 半群性、A7 形式化。

## 文件

- `G*.md`、`A*.md`：正文，与仓库 `papers/` 同名文件一致。
- `docx/*.docx`：由 `papers/build_docx.py` 生成，经 LibreOffice 逐页渲染核对七节齐全、无空白页。
- `INDEX.md`：仓库内的索引表。

## 导读版对照

| 技术版 | 导读版 |
|---|---|
| [G1](G1_zero_mode_constraint_map.md) | [PG1 零模态](physics/PG1_zero_modes.md) |
| [G2](G2_constraint_algebra.md) | [PG2 约束代数](physics/PG2_constraint_algebra.md) |
| [G3](G3_coarse_graining_morphism.md) | [PG3 粗粒化](physics/PG3_coarse_graining.md) |
| [G4](G4_spectral_dimension_functional.md) | [PG4 谱维数](physics/PG4_spectral_dimension.md) |
| [G5](G5_log_coefficient_prediction.md) | [PG5 对数系数](physics/PG5_log_coefficient.md) |
| [G6](G6_normalization_amplitude.md) | [PG6 归一化振幅](physics/PG6_amplitude.md) |
| [A1](A1_41_theorems_compilability.md) | [PA1 可编译性](physics/PA1_compilability.md) |
| [A2](A2_millennium_axiom_contamination.md) | [PA2 证明率](physics/PA2_proof_rate.md) |
| [A3](A3_full_corpus_build_rate.md) | [PA3 构建率](physics/PA3_build_rate.md) |
| [A4](A4_log_amplitude_metric_robustness.md) | [PA4 度规稳健性](physics/PA4_metric_robustness.md) |
| [A5](A5_causal_cone_quasi_isometry.md) | [PA5 因果锥](physics/PA5_causal_cone.md) |
| [A6](A6_interlayer_semigroup.md) | [PA6 半群性](physics/PA6_semigroup.md) |
| [A7](A7_mincut_formalization.md) | [PA7 熵界](physics/PA7_mincut_entropy.md) |

## 使用限制

- 每篇第 2 节的文献只到“标题/DOI 已核验”，未逐篇读全文；标“未核实”的页码不得转引。
- 猜想不是结论；判据阈值是设计值，未经数据校准。
- A 系列的仓库事实来自对 `TOE-SYLVA` @ `270b165` 的只读检索；仓库后续变动不自动反映。
