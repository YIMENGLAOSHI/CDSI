---
title: "A7：min-cut 熵界的零 sorry 形式化"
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
# A7：min-cut 熵界的零 sorry 形式化

**TOE 未完成项猜想 · v1.0**

- 日期：2026-12-20
- 上游：[`docs/toe_repo_reading.md`](../docs/toe_repo_reading.md) §6 U1；TOE-SYLVA `papers/数学基础强化_系列/19_…md:37,63,67`
- 证据标记：[F] 已证事实；[L] 文献值；[C] 可计算量；[P] 纯猜想

---

## 1. 对象定义

**定义 1.1（有限图张量网络态）** 设 `G=(V,E)` 为有限图，每条边 `e` 带键维 `χ_e ∈ ℕ`，每个节点 `v` 带张量 `T_v`。态为

```
\|ψ⟩ = Σ_{i_e} ∏_v T_v({i_e}_{e∋v}) \|{i_e}⟩```

**定义 1.2（边界割）** 对 `A ⊆ V`，`∂cut A = { e={u,v} : u∈A, v∉A }`。约化密度矩阵 `ρ_A` 的熵 `S(A)` 满足秩界

```
S(A) ≤ |∂cut A| · log χ_max
```

这是纯秩论证：`ρ_A` 的秩不超过割上键维乘积。

**定义 1.3（形式化目标）** 在 Lean 4 + mathlib 中定义有限图、键维、张量网络态与 `S(A)`，并证明上述不等式；要求

```
0 sorry；#print axioms ⊆ {propext, Classical.choice, Quot.sound}
```

---

## 2. 已有结果与卡点

**仓库事实 [F]**：

- `19_…md:37,63,67` 给 min-cut 秩界的手写证明，明确是纯秩论证。
- 仓库的 Lean 对应模块 `SYLVA_TensorNetwork.lean:48` 是 `theorem contraction_is_matrix_mult : True := trivial`，没有形式化该界。
- `sylva-compile-baseline` 未覆盖该模块；本机无 Lean 工具链。

**文献值 [L]**：

- 《Formalizing chemical physics using the Lean theorem prover》，Digital Discovery，DOI:10.1039/d3dd00077j（2024），✔ DOI 已核验；展示 Lean 可形式化物理，但未做张量网络熵界。
- 《Formalization of physics index notation in Lean 4》，arXiv:2411.07667（2024），✔ 标题已核验；提供记号形式化，不是熵界。

**卡点**：

1. mathlib 没有现成的“张量网络态”与“约化密度矩阵熵”定义；需要先造。
2. `log χ` 的底数与熵的单位要固定，否则不等式差一个常数因子。
3. 秩界需要对矩阵秩与 Kronecker 积的秩不等式；mathlib 有线性代数，但接口需对齐。

---

## 3. 猜想陈述

**猜想 A7 [P]**：

> 在 Lean 4 + mathlib 中，可以定义有限图张量网络态与 `S(A)`，并证明 `S(A) ≤ |∂cut A| · log χ_max`，且证明满足 0 `sorry`、`#print axioms` 仅含 `propext`、`Classical.choice`、`Quot.sound`。

量词：`∃` 形式化，`∀` 有限图与键维，不等式成立。一句话复述：**min-cut 熵界可在 Lean 中无 sorry、无额外公理地证完。**

---

## 4. 可证伪判据

| 项 | 内容 |
|---|---|
| 观测量 | `lake build` 退出码；`#print axioms` 集合；`sorry` 计数 |
| 阈值 | 退出码 0；`sorry=0`；axiom 集合恰为三条标准公理 |
| 样本与尺度 | 单定理 + 两个实例（单边、三节点链）作为回归测试 |
| 判定 | 编译失败、出现 `sorry`、或出现额外 axiom，猜想失败 |
| 最便宜早停 | 先形式化 `χ=2`、`\|∂cut A\|=1` 的单边情形；若这一步就需要额外公理，停止 |

---

## 5. 需要补的量

| 量 | 来源 | 状态 |
|---|---|---|
| Lean 4 + mathlib | 需安装/缓存 | 本机缺 |
| 有限图与割的定义 | mathlib 图论或自写 | 部分可给 |
| 张量网络态与 `ρ_A` | 需新写 | 需新做 |
| 秩不等式 | 线性代数 | 需新写 |
| 算力 | 单定理形式化，首次编译 mathlib 数小时；增量分钟级 | 需长时任务 |

---

## 6. 被推翻意味着什么

- **若必须引入额外公理**：U1 的“纯秩论证”在形式化层面不成立，IF2 的工具档从 C 降为 D。
- **若只能对 `χ=2` 成立**：猜想降为特例；一般键维需另证。
- **若定义 `S(A)` 需要假设态为纯态/归一化**：说明原证明漏了前提；这是**口径错**，需补条件后重述。
- **若编译失败但手写证明无误**：属工程问题，不否定数学结论；A7 保持“未验证”。

---

## 7. 限制与不适用范围

1. 只处理有限图、有限键维；连续变量与全息连续极限不在范围。
2. 只证上界，不证紧性；`S(A)` 可能远小于界。
3. 不处理近似张量网络、MPS 规范固定等工程细节。
4. 不声称该界足以建立全息映射；它只是熵上界工具。
5. 若 `log` 的底数改变，不等式形式不变但常数变；形式化时必须固定底数。
