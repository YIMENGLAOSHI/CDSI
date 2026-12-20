# CDSI 项目状态（2026-12-21）

> 本报告汇总截至 2026-12-20/21 的交付、实测与未完成项。
> 口径：只写已经落盘、可核对的内容；未跑完的实验明确标“未完成”。不把设计当结果。

---

## 1. CDSI 的定位与三层结构

CDSI 的定位是：**用一个具体的、可计算的索网/分形临界系统，去检验“从微观约束到宏观标度”的推导链，并把这条链拆成可复用算子模板。** 它不是一个已经成立的万物理论，也不是一个已验证的范式生成器。

### 第一层：具体系统

对象是有限索网与分形层级网：

- 约束复形 `(V,E,K,B)`：结点、绳、约束矩阵、边界矩阵；
- 层级网 `G_ℓ`：按 `k=3, r=0.46` 一类参数生成，带孔洞族；
- 可观测量：零模数 `N0`、刚度谱、返回概率 `P(t)`、谱维数 `d_s`、热力学曲率、对数振幅。

**现状：有模型、有生成脚本、有局部数值复核**（例如 `k=3, r=0.46` 时 `kr=1.38`、`D_f≈1.4148`），但**没有完成系统性实验**，也没有把任何一条猜想跑到论文级判据。

### 第二层：算子模板

把“抽象、降维、升维、递归、耦合、对偶、拓扑、涌现、进化、证伪”10 个算子，与 3 条候选接口、8 个可观测量组合，形成 240 格枚举：

| 接口 | 可执行 | 有条件 | 空格 |
|---|---:|---:|---:|
| IF1 约束计数与规范自由度 | 10 | 10 | 60 |
| IF2 分层 RG 与张量网络全息 | 19 | 26 | 35 |
| IF3 `d_u=2` 与对数修正 | 11 | 14 | 55 |

**现状：模板已写出，全部是猜想，没有任何一格被实验判定为“成立”。** 三条接口在 `docs/interface_construction.md` 里按六元组逐字段检查，结论均为**未建成**（缺 `φ`、缺靶侧定义、缺阈值）。

### 第三层：范式生成

指“从这套模板自动生成新的可检验猜想，并跨系统迁移”。

**现状：未建立。** 13 篇猜想是人工写出的模板示例，不是生成器的输出；没有任何跨系统迁移被验证。**不能主张“CDSI 已具备范式生成能力”。**

---

## 2. 已交付清单

### 2.1 猜想论文

| 项 | 位置 | 数量 | 状态 |
|---|---|---|---|
| 技术版 | `papers/G*.md`、`papers/A*.md` | 13 篇 | 已合并 |
| 技术版 docx | `papers/docx/*.docx` | 13 份 | 已逐页渲染核对 |
| 导读版（物理学读者） | `papers/physics/*.md` | 13 篇 | 已合并 |
| 索引 | `papers/INDEX.md`、`papers/README.md`、`papers/physics/README.md` | 3 份 | 已合并 |
| 打包 | `/workspace/CDSI_conjectures_2026-12-20.zip`、`/workspace/CDSI_conjectures_physics_2026-12-20.zip` | 2 个 | 已生成 |

13 篇编号：G1 零模映射、G2 约束代数、G3 `R_b` 态射、G4 `d_u` 泛函、G5 对数系数、G6 归一化振幅；A1 可编译性、A2 千禧年公理污染、A3 全库构建率、A4 度规稳健性、A5 因果锥、A6 半群性、A7 min-cut 形式化。

### 2.2 框架与审计文档

| 文档 | 内容 |
|---|---|
| `docs/interface_construction.md` | 接口六元组定义、构造步骤、组合律、冲突检测；IF1–IF3 重写为“未建成” |
| `docs/emergence_position.md` | 涌现定位：不属于对称破缺/拓扑序，只能归入“无热阻塞”残余类，证据 C |
| `docs/network_hole_theory.md` | 网洞理论：层级孔洞、标度 ansatz、`d_u=2` 与对数修正的物理图像 |
| `docs/rg_literature.md` | RG 文献调研：秩计数不是 RG、网络 RG、MERA/cMERA |
| `docs/toe_repo_reading.md` | TOE-SYLVA 通读：目录、方法、术语、E/H/V 三类结论 |
| `docs/toe_sylva_claim_audit.md` | E1–E10 逐条审计：真证明/公理/空转/引用外部 |
| `docs/toe_sylva_open_conjectures.md` | 18 条未完成项：7 开放、6 部分解决、5 定义不清 |
| `docs/toe_bridge.md`、`toe_bridge_candidates.md`、`toe_bridge_grid.md` | 接口裁决、14 条候选命题、240 格枚举 |
| `docs/A1_compile_report.md` | A1 实测 |
| `docs/A3_corpus_compile_report.md` | A3 抽样实测 |

### 2.3 AI 数学调研

在独立仓库 `YIMENGLAOSHI/ai-lean-math`：

- `docs/ai_lean_landscape.md`：14 个仓库的 star、提交时间、Lean 文件数、`sorry`/`axiom`、编译声明、本地验证状态；
- `docs/interface_gap_conjectures.md`：6 个接口缺口的猜想与对照表（0 条已在盘点仓库中做到）。

---

## 3. A1 实测结论（已完成）

- 工具链：Lean 4.29.0（commit `98dc76e3c0a9b856c9b98726b713fb04fab16740`），mathlib `8a178386ffc0f5fef0b77738bb5449d50efeea95`；
- 对象：TOE-SYLVA @ `270b165bfc45adeebfb2626030fdf5793f7aae31`；
- 四个模块全部构建通过：`SYLVA_ReplicatorCore`（3 定理）、`SYLVA_CHSHCore`（2）、`SYLVA_Causality`（14）、`PhysicalChemistry.ReactionNetwork`（22）；
- **41/41 定理通过 `#print axioms` 检查；4 条本地 axiom 依赖命中 0 次**；
- 依赖集合只有标准公理：40 条为 `propext, Classical.choice, Quot.sound`，1 条为 `propext, Quot.sound`。

边界：只证明“能编译、依赖干净”，不证明物理陈述正确；结论绑定上述版本。

---

## 4. A3 与 A2 的完成状态

### 4.1 A3：未完成全量，只完成抽样并因规则停止

- 语料口径：工程根内 22,311 个 `.lean`（任务文本的 22,453 包含工程根外目录，差值 142）。
- 计划分层抽 300 个；执行到第 43 个时 100% 未通过，触发“>50% 即停”，未跑全量。
- 43 个结果：**通过 0**；`unknown target` 29（文件不在 `lakefile.lean` 的 roots，`lake build` 根本无法以模块名寻址）；超时 11；版本不匹配 2（如 `Nat.pow_le_pow_of_le_right` 已不存在）；缺 import 1。
- 补充口径：另用 `lake env lean` 直接展开，停止前完成 7 个，其中 1 个通过（`MathematicalTools/LocalGlobalTemplate.lean`）。

**结论：本轮没有得到“全库编译率”。** 不是“测出来 0%”，而是 67% 的抽样落在构建口径之外。要得到真实比例，必须先把文件纳入 roots，或改用逐文件 `lean` 展开并跑全量；两者都未做。

### 4.2 A2：未完成 100 条，进行到 92 条

- 抽样：从无 `sorry` 的文件中抽 100 条 theorem，逐条在源文件副本末尾追加 `#print axioms`，用 `lake env lean` 执行；
- 执行到 **92/100** 时被叫停；
- 其中 **29 条成功打印依赖**，其余因模块无法展开（缺 import、未知常量、超时）没有输出；
- 29 条依赖集合：14 条为标准三条公理，12 条含 `sorryAx`，2 条仅 `propext`，1 条为 `propext, Quot.sound`；
- **6 条千禧年相关 axiom 的依赖命中数：0**；
- 另有 2 条日志出现 `CookLevin` 字样，但都是 `unknown identifier` 报错，不是依赖命中。

**结论：在已检查的 29 条里，没有发现千禧年公理污染；但 63 条未取得依赖输出，A2 不能判定为“完成”，也不能写“3.91% 已排除污染”。**

---

## 5. 仓库内文件索引

```
docs/
  A1_compile_report.md              A1 实测
  A3_corpus_compile_report.md      A3 抽样实测
  interface_construction.md         接口六元组与未建成判定
  emergence_position.md             涌现定位
  network_hole_theory.md            网洞理论
  rg_literature.md                  RG 文献
  toe_repo_reading.md               TOE-SYLVA 通读
  toe_sylva_claim_audit.md          E1–E10 审计
  toe_sylva_open_conjectures.md     18 条未完成项
  toe_bridge.md                     接口裁决
  toe_bridge_candidates.md          14 条候选命题
  toe_bridge_grid.md                240 格枚举
  PROJECT_STATUS_2026-12-21.md      本文件
papers/
  G1..G6_*.md, A1..A7_*.md          技术版 13 篇
  INDEX.md, README.md               索引与两版说明
  docx/                             13 份 docx
  physics/                          导读版 13 篇 + README
scripts/                            build_docx.py、render_check.sh、toe_bridge_grid.py
data/                               toe_bridge_candidates.json、toe_bridge_grid.csv
```

---

## 6. 未完成与下一步

| 项 | 状态 | 下一步 |
|---|---|---|
| A2 剩余 8 条 + 63 条不可检查 | 未完成 | 修 import/roots，或对可构建模块做定向检查；不能补写结果 |
| A3 全库编译率 | 未完成 | 先对齐 `lakefile` roots 与 22,311 个文件，或改用逐文件 `lean` 全量 |
| G1–G6 实验 | 未做 | 按各篇第 5 节试件与阈值执行 |
| A4–A7 实验 | 未做 | 同上；A7 需 Lean 形式化环境 |
| IF1–IF3 接口 | 未建成 | 补靶侧定义、`φ` 与阈值；当前不能称“接口” |
| 第三层范式生成 | 未建立 | 先完成第二层的单格验证，再谈生成 |

---

## 7. 不能主张的结论

1. **不能主张“CDSI 已具备范式生成能力”。** 第三层没有建立，13 篇猜想是人工模板，不是生成器输出。
2. 不能主张 TOE 或万物理论已成立；TOE-SYLVA 的审计只确认了 41 条定理可编译，且语料层有大量空转与公理。
3. 不能主张三条接口已建成；按六元组检查，IF1–IF3 均为未建成。
4. 不能主张“全库编译率低于 90%”或“全库 0% 可编译”；A3 只说明 roots 覆盖不足，未得到全库比例。
5. 不能主张“3.91% 已排除千禧年公理污染”；A2 只检查了 29 条，未完成 100 条。
6. 不能主张任何一条 G/A 猜想已被验证；所有判据都是设计值，没有实验数据。
7. 不能把“能编译”当作“物理正确”；A1 只测构建与依赖。

---

## 8. 一句话总结

**第一层有模型、第二层有模板、第三层没有；A1 已实测通过，A3 因构建口径只做了抽样，A2 进行到 92/100 且已查的 29 条未见千禧年公理污染。当前最诚实的定位是“可检验猜想的集合与一套实测流程”，不是“已成立的统一理论”。**
