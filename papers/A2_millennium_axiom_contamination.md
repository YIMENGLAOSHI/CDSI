---
title: "A2：3.91% 证明率是否夹带千禧年公理"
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
# A2：3.91% 证明率是否夹带千禧年公理

**TOE 未完成项猜想 · v1.0**

- 日期：2026-12-20
- 上游：[`docs/toe_sylva_claim_audit.md`](../docs/toe_sylva_claim_audit.md) §3.3；[`papers/INDEX.md`](INDEX.md)
- 证据标记：[F] 已证事实；[L] 文献值；[C] 可计算量；[P] 纯猜想

---

## 1. 对象定义

**定义 1.1（手工语料）** TOE-SYLVA 的“手工语料”指 `sylva_formalization/` 中非批量生成的定理文件；论文报告其定理总数为 `571,611`，其中“诚实证明”为 `22,328`，比例 `3.91%`。

**定义 1.2（公理依赖图）** 以 theorem 为节点、以 `#print axioms` 输出为边，构造有向图 `G_ax`：`t → a` 表示定理 `t` 依赖 axiom `a`。令

```
Dep_M(t) = 1  若 t 的依赖闭包含千禧年 axiom
           0  否则
R_M = Σ_t Dep_M(t) / 22,328
```

**定义 1.3（千禧年 axiom 集合）** 本轮已定位 6 条声明：

```
yang_mills_mass_gap_axiom      releases/src/Complexity.lean:958
hodge_conjecture_axiom         releases/src/Hodge.lean:483
CookLevinReduction             SylvaFormalization/Computability/CookLevin.lean:112
CookLevin                      SylvaFormalization/archive/v5_4x/SAT_CookLevin_v5_42.lean:372
FirstFourZerosRH               releases/src/RiemannHypothesis.lean:324
BSD_known_rank_0               SylvaFormalization/archive/BSD_Rank_amputated.lean:321
```

---

## 2. 已有结果与卡点

**仓库事实 [F]**：

- 全语料 260 条 `axiom`，分布在 83 个文件、200 个唯一名：`sylva-compile-baseline/README.md:34`。
- 论文报告 3.91% 与“196 次公理清偿中 71.4% 未转移证明内容”：`framework/paper/main.pdf` 第 1 页。
- 论文没有声明这 22,328 条定理是否逐条排除了千禧年 axiom 依赖；本审计因此标“未核实”。

**文献值 [L]**：

- 《Where Formal Libraries Spend Their Axioms: A Cross-Foundation Measurement》，Zenodo，DOI:10.5281/zenodo.21769846（2026），≈ 非同行评议，仅作方法参照。
- 《zkPi: Proving Lean Theorems in Zero-Knowledge》，DOI:10.1145/3658644.3670322（2024），✔ DOI 已核验；与公理依赖追踪无直接关系，仅说明 Lean 证明可被机器处理。

**卡点**：

1. `#print axioms` 需要逐定理执行，不能靠 `grep` 代替。
2. 依赖闭包可能通过 Mathlib 间接引入 `Classical.choice`，但千禧年 axiom 是本地声明，理论上可追踪。
3. 22,328 条的分母口径由论文定义，本文不重算分母，只算 `R_M`。

---

## 3. 猜想陈述

**猜想 A2 [P]**：

> 在 22,328 条手工定理中，依赖闭包含千禧年 axiom 的比例 `R_M = 0`；若 `R_M>0`，则 3.91% 的“诚实证明率”仍可作为**含公理证明率**成立，但不能称为“无千禧年公理污染”。

量词：`∀t ∈ 手工语料`，`Dep_M(t)=0`。一句话复述：**3.91% 里没有一条依赖千禧年公理。**

---

## 4. 可证伪判据

| 项 | 内容 |
|---|---|
| 观测量 | `R_M`；依赖千禧年 axiom 的定理清单 |
| 阈值 | `R_M = 0` 维持“无污染”；`0 < R_M ≤ 5%` 需重报口径；`R_M > 5%` 判定“诚实证明率”不成立 |
| 样本与尺度 | 22,328 条全量；先抽 100 条做流程校验，再全量 |
| 判定 | 全量 `R_M>0` 即猜想失败（不是比例大小问题） |
| 最便宜早停 | 抽 100 条手工定理跑 `#print axioms`；若出现任一千年 axiom，停止抽样，直接进入全量定位 |

---

## 5. 需要补的量

| 量 | 来源 | 状态 |
|---|---|---|
| 22,328 条定理清单 | 论文口径 + 仓库 `audit/inventory.json` | 部分可给；需与论文口径对齐 |
| `#print axioms` 批处理 | Lean 环境 + 脚本 | 需新写 |
| 依赖图 | 解析 `#print axioms` 输出 | 需新写 |
| 6 条千禧年 axiom 的定位 | 本轮已给文件行号 | 现有材料可给 |
| 算力 | 全量 22,328 条，若已缓存 mathlib，单机数小时 | 需长时任务 |

---

## 6. 被推翻意味着什么

- **若 `R_M>0`**：3.91% 不是“干净证明率”，但仍是“含公理证明率”；这是**口径错**，不是数学错。
- **若 `R_M>5%`**：论文的“诚实”表述失效，需重算并公开污染清单。
- **若无法追踪**（缺少 `#print axioms` 输出）：猜想保持“未验证”，不得写成 0。
- **若只有 archive 目录的定理污染**：可把结论限定到“主线语料”，但必须写明排除规则。

---

## 7. 限制与不适用范围

1. 只查 6 条千禧年声明，不查其他 254 条 axiom；`R_M=0` 不代表无其他公理污染。
2. 不重算 3.91% 的分母；只判定分子是否含污染。
3. 静态 `grep` 不能替代 `#print axioms`；本文不把“未按名引用”当作“无依赖”。
4. 不评价这些公理是否合理；只评价证明率口径。
5. 若 Lean 版本无法复现论文构建，结论绑定到实际使用的版本。
