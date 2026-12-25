---
title: "A1：四模块 41 定理的可编译性"
author: "TOE-SYLVA"
date: "2026-12-25"
version: "v1.0"
status: DRAFT
keywords:
  - "对象定义"
  - "已有结果与卡点"
  - "猜想陈述"
  - "可证伪判据"
---
# A1：四模块 41 定理的可编译性

**TOE 未完成项猜想 · v1.0**

- 日期：2026-12-20
- 上游：[`docs/toe_sylva_claim_audit.md`](../docs/toe_sylva_claim_audit.md) §2；[`papers/INDEX.md`](INDEX.md)
- 证据标记：[F] 已证事实；[L] 文献值；[C] 可计算量；[P] 纯猜想

---

## 1. 对象定义

**定义 1.1（四模块）** 记

```
M1 = SYLVA_ReplicatorCore.lean         （3 个 theorem）
M2 = SYLVA_CHSHCore.lean               （2 个 theorem）
M3 = SYLVA_Causality.lean              （14 个 theorem）
M4 = PhysicalChemistry/ReactionNetwork.lean （22 个 theorem）
```

合计 41 个 `theorem`，均位于 `sylva_formalization/SylvaFormalization/` 下。

**定义 1.2（本地 axiom）** 四模块内声明了 4 条 `axiom`：

```
causal_precedence_transitive_axiom   SYLVA_Causality.lean:148
arrow_of_time_from_past_hypothesis_axiom  SYLVA_Causality.lean:270
deficiency_zero_theorem              ReactionNetwork.lean:406
thermodynamic_emergence              ReactionNetwork.lean:470
```

它们在文件中只出现于声明行，没有被同文件定理按名引用。

**定义 1.3（编译判定）** 固定 `lean-toolchain` 与 mathlib commit，执行 `lake build`；判定量是退出码、成功模块数、以及每个 theorem 的 `#print axioms` 输出是否含上述 4 条本地 axiom。

---

## 2. 已有结果与卡点

**仓库事实 [F]**：

- 四模块内 `:= trivial` 为 0，代码区 `sorry` 为 0（`SYLVA_Causality.lean:68` 的 “Zero-sorry” 是注释）。
- 41 个定理的证明体是真实证明项，依赖 Mathlib 的 `List` 归纳、`field_simp`、`ring`、`real_inner_le_norm` 等。
- 独立编译基线只测了不依赖 mathlib 的 3,172 个文件，其中含定理的 8 个全部失败；四模块因依赖 Mathlib 被标为“无法验证”，不是“失败”：`sylva-compile-baseline/README.md:23,27,31`。
- 本机没有 `lean`/`lake`/`elan`，本轮未编译。

**文献值 [L]**：

- 《Formalization of physics index notation in Lean 4》，arXiv:2411.07667（2024），✔ 标题已核验；属物理记号形式化，不涉及本仓库。
- 《Formalizing chemical physics using the Lean theorem prover》，Digital Discovery，DOI:10.1039/d3dd00077j（2024），✔ DOI 已核验；同上。

**卡点**：

1. 没有工具链，无法把“证明体真实”升级为“编译通过”。
2. 四模块依赖的 mathlib 版本未在仓库内锁定到 commit；`lean-toolchain` 只给 Lean 版本。
3. 4 条本地 axiom 是否被间接引用，需要 `#print axioms` 才能判定，静态 grep 只能证明“未按名引用”。

---

## 3. 猜想陈述

**猜想 A1 [P]**：

> 在固定 Lean 4 与 mathlib commit 后，`lake build` 对 `M1–M4` 的退出码为 0，41/41 个 theorem 编译通过；且每个 theorem 的 `#print axioms` 不包含上述 4 条本地 axiom（只允许 `propext`、`Classical.choice`、`Quot.sound`）。

量词：`∃` 一组版本锁定，使 `∀t ∈ 41 theorems`，编译通过且无本地 axiom。一句话复述：**锁版本后 41 条全部编译，4 条本地 axiom 不进入依赖。**

---

## 4. 可证伪判据

| 项 | 内容 |
|---|---|
| 观测量 | `lake build` 退出码；成功模块数；每个 theorem 的 `#print axioms` 集合 |
| 阈值 | 退出码 0；成功 4/4 模块；本地 axiom 出现次数 0 |
| 样本与尺度 | 四模块、单次构建；版本锁定写入 `lean-toolchain` 与 `lake-manifest.json` |
| 判定 | 任一模块失败，或任一 theorem 依赖本地 axiom，猜想失败 |
| 最便宜早停 | 只编译 `M1`（3 个 theorem）：若 `M1` 就失败，停止，不必构建全量 mathlib |

---

## 5. 需要补的量

| 量 | 来源 | 状态 |
|---|---|---|
| Lean 工具链 | `elan` + `leanprover/lean4:v4.x` | 本机缺，需新装 |
| mathlib 缓存 | `lake exe cache get` | 需新下载（数 GB） |
| 版本锁定 | 仓库现有 `lean-toolchain` + mathlib 依赖 | 部分可给；commit 需新定 |
| `#print axioms` 批量脚本 | 新增 | 需新写 |
| 算力 | 首次构建 mathlib 数小时；四模块增量编译分钟级 | 需 CI 或长时任务 |

---

## 6. 被推翻意味着什么

- **若 `M1` 失败**：可能是代码错误，也可能是版本不匹配；先判“工具链口径错”，再判“定理错”。
- **若 41 条中部分失败**：E10 从“真证明”降为“部分可编译”；失败的 theorem 需逐条定位，不能整体否定。
- **若编译通过但依赖本地 axiom**：E10 降为“公理假设”；`#print axioms` 的输出必须原样记录。
- **若只允许标准公理但出现 `sorryAx`**：说明仍有隐藏 `sorry`，审计结论“0 sorry”需修正。

---

## 7. 限制与不适用范围

1. 只针对这 4 个模块的 41 条，不外推到 `sylva_formalization/` 全库。
2. 不评价定理的物理意义，只评价编译与依赖。
3. 不保证未来 mathlib 版本仍可编译；结论绑定到锁定 commit。
4. 若定理依赖未声明的本地文件，`lake build` 可能通过而 `#print axioms` 暴露问题；两者都要看。
5. 本文不把“编译通过”等同于“数学正确”；只把“编译失败”当作硬否证。
