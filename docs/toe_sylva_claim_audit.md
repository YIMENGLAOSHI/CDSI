# TOE-SYLVA E1–E10 可信度审计

> **审计对象**：`YIMENGLAOSHI/TOE-SYLVA` @ `270b165bfc45adeebfb2626030fdf5793f7aae31`（只读，未改动仓库）。
> **被审清单**：`docs/toe_repo_reading.md` §3 的 E1–E10。
> **审计日期**：2026-12-20。
> **工具限制**：本机没有 `lean` / `lake` / `elan`，也没有 mathlib 缓存，无法真实编译。因此“真证明”只表示**证明体是真实证明项、依赖可列、无 `sorry`/`axiom` 引入**；编译状态单列，不冒充已验证。

---

## 0. 判定口径

| 状态 | 判据 | 本审计要求的最小证据 |
|---|---|---|
| 真证明 | 有 `theorem` 名；证明体不是 `trivial`/`True`；依赖可列；无 `sorry`；不引用本地 `axiom` | 定理名 + 文件行号 + 依赖 + 编译状态 |
| 公理假设 | 主张依赖 `axiom` 声明 | axiom 名 + 文件行号 + 是否被定理引用 |
| `:= trivial` 空转 | 定理结论是 `True` 或证明体是 `trivial` | 文件数 + 实例数 + 例证 |
| 引用外部结果 | 主张由另一仓库/论文给出，本仓未复算 | 出处 + 是否独立复算 |

**必须说明的方法问题**：E1–E5、E9 不是数学命题，而是自述、定义、治理声明与度量登记。把它们强行塞进四态会制造假精度，所以本审计对这类条目标为**“非定理（四态不适用）”**，并在汇总表单独计数；E6–E8、E10 才进入四态。

---

## 1. 逐条审计

| 编号 | 主张（缩写） | 状态 | 关键证据 | 依赖链含千禧年 axiom？ |
|---|---|---|---|---|
| E1 | 仓库不是已完成的万物理论 | **非定理**（自述） | `README.md:8` | 不适用（无代码依赖） |
| E2 | 编译≠语义验证；桥接≠吞并；规模≠进展；愿景未闭环 | **非定理**（治理共识） | `README.md:61,63,64,65` | 不适用 |
| E3 | CNF 是自定义术语；描述格式≠物理模型 | **非定理**（定义） | `CNF_RESTRUCTURING_2026.md:13,30`；`MATH_PHYSICS_WORLDVIEW_2026.md:19` | 不适用 |
| E4 | 四级声明分层 | **非定理**（治理定义） | `proof_status.md:18-21` | 不适用 |
| E5 | O1–O10 未闭合；旧 8/10 撤回 | **非定理**（登记） | `OPEN_PROBLEMS.md:16-25,31` | 不适用 |
| E6 | 22,453 lean；3,158 空文件；8/8 编译失败；260 axiom | **引用外部结果**（独立审计仓） | `sylva-compile-baseline/README.md:23,27,31,34` | **是**（语料层，见 §3） |
| E7 | 常数涌现断言均为 Indicator | **引用外部结果**（kill-test 仓） | `constants_audit.md:3,7-10`；`REPORT.md:7,19` | 否（审计对象是常数推导，未触及千禧年 axiom） |
| E8 | 诚实证明率 3.91%；71.4% 清偿无证明内容 | **引用外部结果**（本仓论文，未独立复算） | `framework/paper/main.pdf` 第 1 页 | **未核实**（未做逐定理依赖追踪） |
| E9 | 146,061 文件；401 组重复；批量 Proven 不计进展 | **非定理**（内部度量） | `REPO_CONSENSUS_COHERENCE_2026.md:8,9,28` | 不适用 |
| E10 | 四个局部核心“已核实” | **真证明（部分）+ 公理（部分）** | 见 §2 | **否**（四模块只 import Mathlib） |

### E1–E5、E9：为什么不是四态

- E1/E2 是仓库对自身的定位与治理共识，可由文件逐字复核，但不是定理，也没有证明义务。
- E3/E4 是定义与登记格式；定义可以自洽或不自洽，但不能说“被证明”。
- E5 是开放问题登记；它的价值在于“承认未解决”，不是数学结论。
- E9 是度量结果（文件数、重复组数），属仓库事实，不是定理。

这六条如果被写成“已证明”，才是真正的问题；本审计不给它们伪造的数学身份。

---

## 2. E10 深挖：四个模块

| 模块 | 定理数 | 本地 axiom | 代码区 `sorry` | `:= trivial` | 证明体 | 编译状态 | 千禧年 axiom |
|---|---:|---:|---:|---:|---|---|---|
| `SYLVA_ReplicatorCore.lean` | 3 | 0 | 0 | 0 | 真实（归纳 + `field_simp`/`ring`） | **未验证**（无工具链） | 无 |
| `SYLVA_CHSHCore.lean` | 2 | 0 | 0 | 0 | 真实（内积不等式链） | **未验证** | 无 |
| `SYLVA_Causality.lean` | 14 | 2 | 0 | 0 | 真实 + 2 条未被引用的 axiom | **未验证** | 无 |
| `PhysicalChemistry/ReactionNetwork.lean` | 22 | 2 | 0 | 0 | 真实（矩阵秩/子空间） | **未验证** | 无 |

合计 41 个定理、4 条本地 axiom、0 个 `:= trivial`、0 个代码区 `sorry`。`SYLVA_Causality.lean:68` 的 “Zero-sorry” 是注释文字，不是 `sorry` 项。

### 2.1 真证明：定理名与依赖

| 定理 | 位置 | 依赖（Mathlib 侧） | 备注 |
|---|---|---|---|
| `sum_replicatorWithMean` | `SYLVA_ReplicatorCore.lean:43` | `List` 归纳、`weightedFitness` 定义、`ring` | 证明体完整 |
| `replicator_sum_zero` | `:62` | 上一条、`IsProbabilityVector`、`field_simp`、`ring` | README 所指的守恒命题 |
| `replicator_zero_mass_counterexample` | `:76` | `norm_num` | 零质量反例，验证“无守卫版本为假” |
| `chsh_le_two_sqrt_two` | `SYLVA_CHSHCore.lean:28` | `real_inner_le_norm`、`norm_add_sq_real`、`norm_sub_sq_real`、`Real.sqrt_le_sqrt` | 实内积空间上界 |
| `chsh_abs_le_two_sqrt_two` | `:62` | 上一条、`abs_le` | 绝对值形式 |

Causality 与 ReactionNetwork 的其余 36 个定理同样是真实证明体，代表项：

- `causal_precedence_reflexive`（`SYLVA_Causality.lean:134`），`norm_num`；
- `undirected_interval_relation_not_transitive`（`:122`），反例构造；
- `networkRank'_eq_finrank_colSpan`（`ReactionNetwork.lean:123`），依赖 `Matrix.rank` 与 `Submodule.finrank`；
- `MM_rank_eq_two`（`:710`），依赖 `Matrix.rank` 的具体计算。

**编译状态**：以上均只 import Mathlib（`SYLVA_Causality.lean:72`；`ReactionNetwork.lean:21-27`），本机无法验证。README 自报 CHSH/Causality/CMT 为 8,248 jobs、`#print axioms` 仅 `propext`/`Classical.choice`/`Quot.sound`，本审计**未复现**该输出。

### 2.2 公理假设：名称、行号、是否被引用

| axiom | 位置 | 声明内容 | 是否被定理引用 |
|---|---|---|---|
| `causal_precedence_transitive_axiom` | `SYLVA_Causality.lean:148` | 未来指向 Minkowski 因果前序的传递性 | **否**（全文件仅声明行出现） |
| `arrow_of_time_from_past_hypothesis_axiom` | `SYLVA_Causality.lean:270` | 由“过去假设”导出时间箭头 | **否** |
| `deficiency_zero_theorem` | `ReactionNetwork.lean:406` |  deficiency zero 定理 | **否** |
| `thermodynamic_emergence` | `ReactionNetwork.lean:470` | 热力学涌现假设 | **否** |

结论：这 4 条 axiom 是**孤立声明**，没有被同文件的定理按名引用；它们不构成 E10 定理的证明依赖。按 Lean 的依赖语义，未被引用的 axiom 不进入定理的 `#print axioms`。这也意味着：它们既没有撑起定理，也没有被定理检验。

### 2.3 空转

- E10 四个模块内 `:= trivial` 为 **0**；没有 `True` 结论。
- 空转发生在**语料层**，不在 E10：`sylva_formalization/` 中 `:= trivial` 覆盖 **22,000 个文件**、形式匹配 **544,088 处**；例证 `SYLVA_TensorNetwork.lean:48`、`SYLVA_FractalSpectralDimension.lean:33`、`SYLVA_HolographicQuantum41.lean:23`。
- 因此 E10 不能被称为“空转”，但也不能用 E10 的 41 个定理去代表整个 `sylva_formalization/`。

---

## 3. 千禧年 axiom 依赖链检查

### 3.1 E10（四模块）

- 依赖闭包只有 Mathlib：`SYLVA_ReplicatorCore.lean:17`、`SYLVA_CHSHCore.lean:16`、`SYLVA_Causality.lean:72`、`ReactionNetwork.lean:21-27`。
- 四文件中检索 `yang_mills`、`hodge_conjecture`、`CookLevin`、`FirstFourZerosRH`、`BSD_known`：**0 命中**。
- 结论：**E10 的定理不夹带千禧年 axiom**。

### 3.2 E6（语料层）

- 260 条 axiom 分布在 83 个文件、200 个唯一名（`sylva-compile-baseline/README.md:34`）。
- 千禧年相关至少 6 条声明：
  - `yang_mills_mass_gap_axiom` — `releases/src/Complexity.lean:958`
  - `hodge_conjecture_axiom` — `releases/src/Hodge.lean:483`
  - `CookLevinReduction` — `sylva_formalization/SylvaFormalization/Computability/CookLevin.lean:112`
  - `CookLevin` — `sylva_formalization/SylvaFormalization/archive/v5_4x/SAT_CookLevin_v5_42.lean:372`
  - `FirstFourZerosRH` — `releases/src/RiemannHypothesis.lean:324`（另有 `releases/quarantine/RiemannHypothesis_2026_04_variational_bootstrap.lean:289`）
  - `BSD_known_rank_0` — `sylva_formalization/SylvaFormalization/archive/BSD_Rank_amputated.lean:321`
- 结论：**是**。任何引用“全语料 22,453 个 lean/零 sorry”来支持 TOE 主张的论证，其依赖链都可能经过这批 axiom；E6 已把它们单列，不能当作已证定理。

### 3.3 E8（证明率）

- 3.91% 的口径是“手工语料 22,328/571,611”，论文未声明逐定理排除千禧年 axiom 依赖。
- 本审计未做全量依赖追踪（缺 Lean 工具链），故标 **未核实**，不写成“无”。

---

## 4. 汇总

### 4.1 按 E 条目（十条）

| 状态 | 条数 | 条目 |
|---|---:|---|
| 真证明 | **1** | E10（仅四个模块、41 个定理；编译未验证） |
| 公理假设（作为主状态） | **0** | —（E10 的 2 个模块各含 2 条未被引用的 axiom，见 §2.2） |
| `:= trivial` 空转（作为主状态） | **0** | —（空转在语料层，不在 E1–E10 的单条主张里） |
| 引用外部结果 | **3** | E6、E7、E8 |
| 非定理（四态不适用） | **6** | E1、E2、E3、E4、E5、E9 |

### 4.2 按 claim unit（33 个，互斥计数）

| 状态 | 单元数 | 明细 |
|---|---:|---|
| 真证明 | 4 | E10 的四个模块（编译未验证） |
| 公理假设 | 0 | E10 的 Causality/ReactionNetwork 含 4 条 axiom，但均未被定理引用，故不单列为主状态 |
| 空转 | 0 | 四模块内无 `True`/`trivial` |
| 引用外部结果 | 8 | E6(4) + E7(2) + E8(2) |
| 非定理 | 21 | E1(1) + E2(4) + E3(2) + E4(1) + E5(10) + E9(3) |
| **合计** | **33** | 1+4+2+1+10+4+2+2+3+4 |

### 4.3 直接回答

- **真正被证明的：1 条（E10），且只是四个模块、41 个定理，编译未在本机验证。**
- **靠公理撑着的：0 条主状态；但有 2 个模块各含 2 条未被引用的 axiom，语料层另有 260 条（含 6 条千禧年相关声明）。**
- **空转的：E1–E10 里 0 条；语料层 22,000 个文件、544,088 处 `True := trivial`。**

---

## 5. 审计边界（不扩写结论）

1. 本审计不评价 TOE-SYLVA 的物理对错，只评价 E1–E10 的**证据类型**。
2. 未编译不等于错误；41 个定理的证明体看起来完整，但没有工具链就不能写成“已编译通过”。
3. 未被引用的 axiom 不等于无害；它表示作者把某个命题留成了假设，而不是证明。
4. 本审计未改动 TOE-SYLVA 任何文件；所有读取基于 `/tmp` 下的只读克隆。

---

## 6. 复现

```bash
git clone --depth 1 https://github.com/YIMENGLAOSHI/TOE-SYLVA.git
cd TOE-SYLVA/sylva_formalization/SylvaFormalization
grep -nE "^theorem|^axiom|^import" SYLVA_ReplicatorCore.lean SYLVA_CHSHCore.lean SYLVA_Causality.lean PhysicalChemistry/ReactionNetwork.lean
grep -rn "causal_precedence_transitive_axiom\|arrow_of_time_from_past_hypothesis_axiom\|deficiency_zero_theorem\|thermodynamic_emergence" .
grep -rn "yang_mills_mass_gap_axiom\|hodge_conjecture_axiom\|CookLevin\|FirstFourZerosRH\|BSD_known_rank_0" --include=*.lean .
```
