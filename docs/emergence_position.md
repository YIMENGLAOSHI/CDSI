# 涌现定位：CDSI 的范式诊断与 TOE-SYLVA 的两种读法

> **文档类型**：立场文档（position paper），不是实验报告，也不是对 CDSI 或 TOE-SYLVA 已有结论的追认。本文合并两份同名草稿：一份从 TOE-SYLVA 的**显式涌现定义**出发，一份从其 **Landau–Wilson/EFT 主线**出发；相同结论去重，分歧处并列保留并注明依据。  
> **核验日期**：2026-12-20。  
> **证据标记**：`[F]` 仓库内可核对事实；`[L]` 文献结论；`[C]` 可计算或可复现；`[P]` 本文建议或待验证猜想。  
> **一句话结论**：CDSI 目前**不属于**对称破缺、拓扑序、无热阻塞中的任何一类；它最接近**无热阻塞/刚性渗流**，但四件必备仪器（序参量、系综、热力学极限、普适类）没有一件达到判据（序参量与系综只有部分材料）。缺了这四件之后，“涌现”只剩弱涌现意义上的描述性说法；在弱意义下任何有非平凡宏观模式的元胞自动机都满足，因此它**不构成科学主张**。两条互斥路线中，本文建议先走**路线 B（无热阵营）**；若研究对象是真实索网的热涨落，则必须把路线 A 作为独立模型另建，不能与 B 混用语言。TOE-SYLVA 的显式定义是**定义性弱涌现**，其主线机器是 **Landau–Wilson/EFT + 信息论**；两者分属定义层与机制层，不能互相冒充。

---

## 0. 问题、边界与两种“涌现”

### 0.1 本文要回答的三个问题

1. **分类**：CDSI 说的“涌现”属于哪一类——对称破缺、拓扑序，还是无热阻塞？
2. **缺口**：对照三类范式的判据，CDSI 缺什么？缺了之后“涌现”退化成什么意义上的说法？
3. **指向**：CDSI 现在实际指向什么？两条互斥路线各自要付什么代价，应该选哪条？

### 0.2 评价边界

- 本文只评价仓库中**可核对的文本、代码与数值**，不评价未写出的意图。
- 仓库没有一处明确写出“CDSI 属于 X 类涌现”。它把“涌现”列为 CHARTER 的第二层机制与十个算子之一，并在 ROADMAP 中把 M2 标注为“涌现（临界慢化）”（[CHARTER](CHARTER.md#L3)、[operators.md](operators.md#L148-L160)、[ROADMAP.md](ROADMAP.md#L195)）。因此本文只能按这些文本做诊断，**不替 CDSI 补定义**。
- 文献只核验题名、作者、卷页、DOI；Crossref 不核验论文结论。凡未读原文的数值，本文标注“转引”，不写成已复核事实。无法核验的条目明确写“无法核实”。

### 0.3 两种“涌现”不能混用

CDSI 里的“涌现”至少有两个层次：

| 层次 | 载体 | 当前状态 | 本文是否评价 |
|---|---|---|---|
| **物理系统层** | 索网刚性、储备池临界性、张力单边约束 | M1/M2 有有限尺寸数值，无临界判据 | 是，本文主体 |
| **元层（范式生成）** | CHARTER 的第二层“通用生成机制”、第三层“范式生成系统” | 十个算子全为 `empty_shell`（[README](../README.md#L143)） | 只做区分，不把元层主张当作物理涌现证据 |

把“我们的系统会涌现”与“我们的研究框架能生成新范式”混为一谈，会让后者借前者的物理权威。本文只处理物理系统层；元层主张需要另一套判据，不能由索网数值代替。

> 另外，§2 还要处理 TOE-SYLVA 的“两种读法”（定义层/机制层）；那是关于另一个仓库的文本层次，不是 CDSI 的物理/元层区分。

---

## 1. 三套涌现范式：判据与互不归约

### 1.1 对称破缺（Landau–Wilson）

**核心对象**：序参量场 $m(x)$、自由能泛函 $F[m]$、对称群 $G$ 与残余对称群 $H$。

Landau 自由能写成

$$
F[m]=\int d^dx\left[\frac{\kappa}{2}(\nabla m)^2+\frac{a}{2}m^2+\frac{b}{4}m^4-hm\right],
\qquad a=a_0(T-T_c),
$$

序参量、磁化率、关联长度与关联函数在临界点附近满足

$$
m\sim (T_c-T)^\beta,\qquad
\chi\sim |T-T_c|^{-\gamma},\qquad
\xi\sim |T-T_c|^{-\nu},\qquad
G(r)\sim r^{-(d-2+\eta)}.
$$

Wilson 的重整化群把“为什么不同微观系统共享同一组指数”解释为同一不动点的稳定流形；有限尺寸标度则把有限 $L$ 的 rounding 写成

$$
Q(L,T)=L^{\rho/\nu}\,\tilde Q\!\left(L^{1/\nu}(T-T_c)\right).
$$

**可操作判据**（缺一不可）：

| 编号 | 判据 | 可观测形式 |
|---|---|---|
| L1 | 写出 $G\to H$，并构造在 $G$ 下按非平凡表示变换、在 $H$ 下不变的序参量 $m$ | 序参量的变换表；对称性恢复实验 |
| L2 | 存在共轭场 $h$，磁化率 $\chi=\partial m/\partial h$ 在 $T_c$ 发散 | $\chi(T)$ 峰；非线性响应 |
| L3 | 关联长度 $\xi$ 发散，关联函数呈幂律 | 散射/关联函数；$\xi(T)$ |
| L4 | 临界指数满足标度关系，并与 $(d,G,\text{相互作用程})$ 对应的普适类一致 | $\beta,\gamma,\nu,\eta$ 及 Widom/Rushbrooke/Fisher 检验 |
| L5 | 有限尺寸标度坍缩 | 至少 4 个 $L$、跨 ≥1.5 个数量级，剔除任一 $L$ 后指数漂移 <2σ |
| L6 | 辅助证据：畴壁、滞后、对称性恢复、序参量刚度 | 畴壁能、滞后回线、Goldstone 模 |

**适用边界**：必须有自发对称破缺、局域序参量、热力学极限下自由能的非解析性。无热系统、无局域序参量的系统（包括拓扑序与无热阻塞）不能直接套用。

### 1.2 拓扑序

**核心对象**：有能隙的量子基态、拓扑简并、长程纠缠、任意子激发。

拓扑序的判据不是“有洞”或“有 Betti 数”，而是：

| 编号 | 判据 | 可观测形式 |
|---|---|---|
| T1 | 在环面 $T^2$ 等非平凡流形上基态简并，且对局域扰动稳定 | 基态简并度；劈裂随系统尺寸指数小 |
| T2 | 拓扑纠缠熵 $S_A=\alpha L-\gamma$，且 $\gamma=\log\mathcal D>0$ | 纠缠熵面积律修正；$\gamma$ |
| T3 | 无局域序参量、无自发对称破缺 | 所有局域关联函数指数衰减 |
| T4 | 任意子编织、模矩阵、拓扑自旋 | 编织相位；模 $S,T$ 矩阵 |
| T5 | 体-边对应，边界态受体拓扑保护 | 边缘模；无序不打开能隙 |
| T6 | 保持能隙的连续形变不改变拓扑类 | 绝热连通性；拓扑不变量 |

**关键警告**：$b_1$、图论 cycle rank、Betti 数是**同调/图论计数**，不是拓扑序。CDSI 的“拓扑”目前只到“修正 cycle_rank 与 $b_1$ 的概念混淆”（[CRITICAL_CONCLUSIONS](CRITICAL_CONCLUSIONS.md#L17-L21)、[operators.md](operators.md#L132-L146)），没有量子基态、没有长程纠缠、没有拓扑简并。把 $b_1$ 当拓扑序，是范畴错误。

### 1.3 无热阻塞与边缘刚性（athermal jamming / marginal stability）

**核心对象**：零温、准静态、几何约束、配位数 $Z$、冗余度 $\Delta Z$、等静性、边缘稳定性（marginal stability，亦称 marginal rigidity，本文统一译为“边缘稳定性/边缘刚性”）。

Maxwell–Calladine 计数给出

$$
N_0-N_s=dN-N_b-\frac{d(d+1)}{2},
$$

其中 $N_0$ 是内部零模数（已扣除刚体模态），$N_s$ 是自应力态数，$N_b\equiv E$ 是键数。等静（isostatic）意味着 $N_0=N_s=0$。对 $d=2$ 的中心力网络：自由边界有 $d(d+1)/2=3$ 个刚体模态，周期边界没有刚体模态（最后一项为 0）。

$$
Z_c=2d=4\quad\text{(periodic, no rigid modes)},\qquad
Z_c=2d-\frac{d(d+1)}{N}=4-\frac{6}{N}\quad\text{(free boundary, 3 rigid modes)}.
$$

> **仓库内一处不一致**：[M1_SYMBOL_CONTRACT.md](M1_SYMBOL_CONTRACT.md#L23-L24) 写的是自由边界 $Z_c=2d-2/N$，但 [network_hole_theory.md](network_hole_theory.md#L417-L430) 自己用的等静条件是 $E=2V-3$，对应 $Z_c=2E/N=4-6/N$。按 Maxwell–Calladine 标准计数，$d$ 维自由边界有 $d(d+1)/2$ 个刚体模态，等静条件为 $E=dN-d(d+1)/2$，故二维应为 $4-6/N$。本文采用标准计数，并把 `M1_SYMBOL_CONTRACT` 的 $2d-2/N$ 列为待修项 `[C]`。

冗余度定义为

$$
\Delta Z=Z-Z_c,\qquad Z=\frac{2E}{N}.
$$

无热阻塞的核心图像是：在 $T=0$、准静态压缩/剪切下，系统在 $Z\to Z_c$ 时进入**边缘稳定**状态；软模增殖，弹性模量随 $\Delta Z$ 消失，存在发散长度尺度 $\xi\sim|\Delta Z|^{-\nu}$。O'Hern–Silbert–Liu–Nagel 的 $T$-$\phi$-$\Sigma$ 相图把 jamming 点 $J$ 放在 $T=0$、$\Sigma=0$、$\phi=\phi_c$ 处（[L] O'Hern et al. 2003）。

**可操作判据**（缺一不可）：

| 编号 | 判据 | 可观测形式 |
|---|---|---|
| J1 | 明确 $T=0$、准静态协议、无热噪声 | 协议说明；能量最小化步；无 Langevin 噪声 |
| J2 | 定义并测量 $Z$ 与 $\Delta Z$，区分几何配位数与活动配位数 | $Z_{\rm geo}=2E/N$；$Z_{\rm act}=2E_{\rm act}/N$；$\Delta Z$ |
| J3 | Maxwell–Calladine 计数，报告 $N_0,N_s$，检查等静/自应力 | 刚性矩阵秩；零模；全拉自应力态 |
| J4 | 软模与低频态密度，检查边缘稳定性 | 低频谱；参与比；软模局域化 |
| J5 | 有限尺寸标度：至少 4 个 $L$、跨 ≥1.5 个数量级，输出 $\beta,\nu$ 与误差 | 坍缩；剔除任一 $L$ 后指数漂移 <2σ |
| J6 | 系综：≥200 次独立实现/初始条件/协议，报告分布与误差 | $P_{\rm rigid}(p,L)$；临界点分布 |
| J7 | 负对照（方格、过约束格）、协议依赖性与对数修正检验 | 方格负对照；不同协议；幂律 vs 对数修正 |

**关键警告**：无热阻塞**不是热相变**。它没有自由能、没有 Boltzmann 权重、没有“温度”这个控制参数；它的“临界”是几何与协议依赖的。$T=0$ 也不等于“没有涨落”——淬火无序、初始条件、制备协议都会带来系综分布。可以说它是零温下的力学转变，但不能把它写成热力学相变。

### 1.4 为什么三套范式互不归约

| 维度 | 对称破缺 | 拓扑序 | 无热阻塞 |
|---|---|---|---|
| 序参量 | 局域 $m(x)$，按 $G$ 的表示变换 | 无局域序参量；拓扑不变量/长程纠缠 | $Z,\Delta Z$、刚性概率、软模密度 |
| 温度 | 必需；$T_c$ 是控制参数 | 量子基态，$T=0$ 但有量子纠缠 | 无温度；$T=0$ 且无量子振幅 |
| 极限 | 热力学极限 + 自由能非解析 | 非平凡流形 + 能隙 + 长程纠缠 | 有限尺寸几何系综 + 准静态协议 |
| 普适性来源 | 对称性 + 维度 + 相互作用程 | 拓扑类/任意子 | 几何阻挫/等静性/协议 |
| 典型失败模式 | 有限尺寸 rounding 被误认临界 | 拓扑简并被误认基态简并 | 协议依赖被误认普适 |

四段理由：

1. **序参量的定义不同，不能互相替代。** Landau 的 $m$ 是局域场，拓扑序的核心事实是“没有局域序参量也能有相”（[L] Wen 1990; Wen 2017），无热阻塞的“序”是力学约束计数 $Z,\Delta Z$ 与软模结构。把 $Z$ 塞进 Landau 自由能，或把 $m$ 塞进刚性矩阵，都会丢掉对方的关键结构。

2. **温度的角色不同。** Landau–Wilson 依赖热力学极限与自由能非解析；拓扑序是量子基态性质，不需要热系综；无热阻塞明确在 $T=0$、无热噪声下定义。给无热阻塞加温度，得到的是**热 jamming/玻璃化**问题，不是原来的 athermal jamming；把拓扑序说成“热相变”，则丢掉了基态简并与长程纠缠。

3. **极限不同。** Landau 要 $N\to\infty$ 后看自由能奇异性；拓扑序要在非平凡流形上看基态简并；无热阻塞要在有限尺寸几何系综上做标度外推。三套极限不可交换，也不能用一个“大 $N$”同时满足。

4. **存在交叉，但交叉不是归约。** 等静定格点可以有拓扑保护的边界模（[L] Kane & Lubensky 2014），热 jamming 与玻璃转变有交集；这些是**界面问题**，不是“一套范式吃掉另一套”。把“拓扑边界模”当成“拓扑序”，或把“热 jamming”当成“无热阻塞”，都是把界面当成本体。

---

## 2. TOE-SYLVA 的涌现处理：定义层与机制层的合并

### 2.1 访问与范围说明

用户补充说明：**TOE 不是 Theory of Everything，而是 YIMENGLAOSHI 账号下的一个仓库**。实际检查该账号的公开仓库列表，**没有名为 `TOE` 的公开仓库**；与主题对应、可公开克隆的主仓是 [`TOE-SYLVA`](https://github.com/YIMENGLAOSHI/TOE-SYLVA)，另有 `toe-verification`、`sylva-*` 等拆分仓。本文核验的是 `TOE-SYLVA` 主仓的 commit [`270b165`](https://github.com/YIMENGLAOSHI/TOE-SYLVA/tree/270b165bfc45adeebfb2626030fdf5793f7aae31)（2026-12-17）。

处理方式：对全库做 `涌现/emergence/emergent`、`拓扑序/topological order`、`jamming/配位数/isostatic` 检索；逐字阅读与涌现直接相关的文档与章节（`framework/45`、`45_v2`、`62` 全文；`framework/40`、`02`、`69`、`09` 的相关章节；`sylva_formalization/SylvaFormalization/MathematicalTools/Renormalization_Group_Formalization.lean` 的定义与 §7；`framework/proof_status.md`、`README.md`、`CNF_RESTRUCTURING_2026.md` 的治理口径）。仓库共约 2.6 万个文件（含大量生成/归档 Lean 文件），本文没有逐行阅读全部 Markdown；以下只对读过的文档负责。

> 如果用户指的是另一个私有 `TOE` 仓库，本节**不能代表它**；在没有访问权限的情况下，只能标注“无法核实”，不能替它补写。

### 2.2 读法 A：仓库的显式定义（定义层）

这份读法来自 main 上已有的同名文档，依据是 TOE-SYLVA 的**显式定义**，而不是它的某一章物理叙事。

- **Lean 中的定义**：[`Renormalization_Group_Formalization.lean`](https://github.com/YIMENGLAOSHI/TOE-SYLVA/blob/270b165bfc45adeebfb2626030fdf5793f7aae31/sylva_formalization/SylvaFormalization/MathematicalTools/Renormalization_Group_Formalization.lean#L9-L11) 把“涌现”定义为：性质 $P$ 在尺度 $L$ 涌现，当且仅当 (1) $P$ 只依赖粗粒化自由度；(2) $P$ 对 cutoff $\Lambda\sim1/L$ 以上的微观细节不敏感；(3) $P$ 可由有效理论计算而不引用 UV completion（[同文件 §7](https://github.com/YIMENGLAOSHI/TOE-SYLVA/blob/270b165bfc45adeebfb2626030fdf5793f7aae31/sylva_formalization/SylvaFormalization/MathematicalTools/Renormalization_Group_Formalization.lean#L220-L226)）。这是一个 `structure EmergentProperty` 的定义，不是定理。
- **TOE-62 的条件化定义**：[`framework/62`](https://github.com/YIMENGLAOSHI/TOE-SYLVA/blob/270b165bfc45adeebfb2626030fdf5793f7aae31/framework/62_mathematical_hierarchy_emergence.md#L8-L15) 的状态写明“方法论定义与研究计划；不是已证物理层级定律”，并撤回 1.0 版多项全称结论；§3.1 要求候选涌现/粗粒化映射同时满足“宏观态由微观态按已知规则得到、任务集内保留预测能力、误差有界、说明丢弃信息”四条。
- **其余“层化=涌现”的表述是定义/纲领，不是机制**：[`framework/109`](https://github.com/YIMENGLAOSHI/TOE-SYLVA/blob/270b165bfc45adeebfb2626030fdf5793f7aae31/framework/109_renormalization_group_cnf.md) 的“Postulate 109.1 — RG = 因果网络分层”是 DRAFT 假设，文件头自认 AI 辅助生成；[`framework/26`](https://github.com/YIMENGLAOSHI/TOE-SYLVA/blob/270b165bfc45adeebfb2626030fdf5793f7aae31/framework/26_holographic_principle.md#L17) 把全息原理写成层间伴随的实例，是框架映射，且同一仓库在 [`papers/数学基础强化_系列/19_…md:42`](https://github.com/YIMENGLAOSHI/TOE-SYLVA/blob/270b165bfc45adeebfb2626030fdf5793f7aae31/papers/%E6%95%B0%E5%AD%A6%E5%9F%BA%E7%A1%80%E5%BC%BA%E5%8C%96_%E7%B3%BB%E5%88%97/19_%E5%BC%A0%E9%87%8F%E7%BD%91%E7%BB%9C%E4%B8%8E%E5%85%A8%E6%81%AF%E7%BA%A0%E7%BC%A0_%E4%BB%8EMERA%E5%88%B0%E6%97%B6%E7%A9%BA%E6%B6%8C%E7%8E%B0%E7%9A%84%E4%BF%A1%E6%81%AF%E5%87%A0%E4%BD%95.md#L42) 把该断言降级为“猜想 6.1”；[`framework/62`](https://github.com/YIMENGLAOSHI/TOE-SYLVA/blob/270b165bfc45adeebfb2626030fdf5793f7aae31/framework/62_mathematical_hierarchy_emergence.md#L13-L15) 明确“层级”至少有六种含义，且不存在已知的统一全局排序；[`CNF_RESTRUCTURING_2026.md`](https://github.com/YIMENGLAOSHI/TOE-SYLVA/blob/270b165bfc45adeebfb2626030fdf5793f7aae31/framework/CNF_RESTRUCTURING_2026.md#L30) 强调这只是理论描述格式，不是具体物理模型。
- **治理口径**：[`framework/proof_status.md`](https://github.com/YIMENGLAOSHI/TOE-SYLVA/blob/270b165bfc45adeebfb2626030fdf5793f7aae31/framework/proof_status.md#L18-L21) 区分 THEOREM / CLAIM / CONJECTURE；[`README.md`](https://github.com/YIMENGLAOSHI/TOE-SYLVA/blob/270b165bfc45adeebfb2626030fdf5793f7aae31/README.md#L63) 明确“局部桥接不等于理论吞并”。仓库里还有大量 `theorem ... : True := trivial` 占位（如 [`SYLVA_HolographicQuantum41.lean:23`](https://github.com/YIMENGLAOSHI/TOE-SYLVA/blob/270b165bfc45adeebfb2626030fdf5793f7aae31/sylva_formalization/SylvaFormalization/SYLVA_HolographicQuantum41.lean#L23)、[`SYLVA_FractalSpectralDimension.lean:33`](https://github.com/YIMENGLAOSHI/TOE-SYLVA/blob/270b165bfc45adeebfb2626030fdf5793f7aae31/sylva_formalization/SylvaFormalization/SYLVA_FractalSpectralDimension.lean#L33)），不能计为证明。

**读法 A 的结论**：TOE-SYLVA 的显式定义是**定义性弱涌现**（definitional weak emergence）——它只说明“哪些性质可以被粗粒化描述”，不提供序参量、控制参数、自由能或拓扑不变量。按这个定义，它**不能**把自己归入对称破缺、拓扑序或无热阻塞中的任何一类；“无热阻塞”只是在排除法意义上的残余标签，证据等级为 C，且仓库自己没有给出 $Z$、$\Delta Z$、等静性或边缘稳定性判据。

### 2.3 读法 B：仓库的主线机器（机制层）

这份读法来自本分支，依据是 TOE-SYLVA 的**主要理论文档**用了哪套物理机器。

| 文档 | 处理方式 | 归类 |
|---|---|---|
| [`framework/45_complex_systems_emergence.md`](https://github.com/YIMENGLAOSHI/TOE-SYLVA/blob/270b165bfc45adeebfb2626030fdf5793f7aae31/framework/45_complex_systems_emergence.md) | 以序参量、Landau 自由能、临界指数、有限尺寸标度、RG 不动点、EFT 塔为主线；另加信息论/因果涌现（有效信息 $EI$）与层化 EFT | **Landau–Wilson 临界现象 + EFT + 信息论** |
| [`framework/45_complex_systems_emergence_v2.md`](https://github.com/YIMENGLAOSHI/TOE-SYLVA/blob/270b165bfc45adeebfb2626030fdf5793f7aae31/framework/45_complex_systems_emergence_v2.md) | 用 Kolmogorov 复杂度、RG 不动点的范畴结构、相变的同调理论、Fisher 信息度量强化“涌现的数学定律” | 同上，偏形式化/纲领 |
| [`framework/40_algebraic_topology_condensed_matter.md`](https://github.com/YIMENGLAOSHI/TOE-SYLVA/blob/270b165bfc45adeebfb2626030fdf5793f7aae31/framework/40_algebraic_topology_condensed_matter.md) | 开篇即“从 Landau 对称性破缺到拓扑序”，讲拓扑绝缘体、Chern 数、$Z_2$、K-理论、任意子 | **拓扑序作为凝聚态专题**，不是 TOE 自身涌现定义 |
| [`framework/02_emergence_theory_review.md`](https://github.com/YIMENGLAOSHI/TOE-SYLVA/blob/270b165bfc45adeebfb2626030fdf5793f7aae31/framework/02_emergence_theory_review.md) | 综述弦网凝聚、ER=EPR、因果集、Verlinde 等“电荷/引力涌现”方案，含拓扑序 | 文献综述，非自身判据 |
| [`framework/69_soft_matter_active_matter.md`](https://github.com/YIMENGLAOSHI/TOE-SYLVA/blob/270b165bfc45adeebfb2626030fdf5793f7aae31/framework/69_soft_matter_active_matter.md) | 只在软物质流变学里提到 jamming 体积分数 $\phi_J$ 与剪切增稠；没有 $Z$、$\Delta Z$、等静性、边缘稳定性判据 | **未把无热阻塞当作涌现范式** |
| [`framework/09_other_constants_derivation.md`](https://github.com/YIMENGLAOSHI/TOE-SYLVA/blob/270b165bfc45adeebfb2626030fdf5793f7aae31/framework/09_other_constants_derivation.md) | 章首明确把 $M_W$ 等“涌现推导”判为 **Indicator（带隐藏自由尺度的拟合），非 Metric 推导** | 自身审计的负结果 |
| [`README.md`](https://github.com/YIMENGLAOSHI/TOE-SYLVA/blob/270b165bfc45adeebfb2626030fdf5793f7aae31/README.md) | 定位为“可审查的数学物理与形式化研究工程”，不宣称完成万物理论；证据分级 | 总口径 |

**读法 B 的结论**：TOE-SYLVA 的主线机器是 **Landau–Wilson 临界现象 + 有效场论 + 信息论/因果涌现**。它谈拓扑序，但把拓扑序当作凝聚态物理的一个专题，没有把“拓扑序”当作自身涌现主张的判据；无热阻塞在 `framework/69` 中只作为软物质 rheology 的 jamming 体积分数出现，没有 $Z$、$\Delta Z$、Maxwell 计数、边缘稳定性。

### 2.4 合并裁决：两种读法不矛盾，但不能互相冒充

| 问题 | 读法 A（定义层） | 读法 B（机制层） |
|---|---|---|
| TOE-SYLVA 的“涌现”是什么？ | 定义性弱涌现：$P$ 只依赖粗粒化自由度，对 UV 不敏感 | 主线机器是 Landau–Wilson 临界现象 + EFT + 信息论 |
| 属于对称破缺吗？ | 否；定义不要求对称群/序参量（强：缺结构，不是缺数据） | 使用 Landau–Wilson 语言，但没有测出序参量/指数；不是已完成主张 |
| 属于拓扑序吗？ | 否；定义不涉及长程纠缠/基态简并（强） | 拓扑序只作为凝聚态专题；不是自身涌现判据 |
| 属于无热阻塞吗？ | 只在“排除法”意义上残余，C 级；无 $Z/\Delta Z$ 判据 | 没有；仅有软物质 jamming 体积分数 |
| 证据等级 | C：定义/分类，不是机制 | 探索性框架，不是已证物理 |

> 注意：这里说的“残余类”不是 §1.3 的 athermal jamming。前者只是“不属于前两类”的排除法标签；后者要求 $Z$、$\Delta Z$、等静性、边缘稳定性与有限尺寸标度。把两者同名，正是旧稿最容易被误读的地方。

裁决如下：

1. **若问“TOE-SYLVA 显式定义的涌现是哪一类”**：它是**定义性弱涌现**，不属于三套范式中的任何一类；“无热阻塞”只是排除法残余，C 级，且仓库自己没有把它写成可操作的 athermal jamming 框架。
2. **若问“TOE-SYLVA 主线用的是哪套物理机器”**：它最接近 **Landau–Wilson/EFT**，拓扑序是它讨论的一个凝聚态专题，无热阻塞基本缺席。
3. **两种读法不是矛盾，而是层次不同**：A 回答“什么算涌现”，B 回答“用什么物理语言描述”。仓库没有把两者统一；`framework/62`（v2.0 证据审计重写）是当前更权威的自我定义，并明确撤回 1.0 的全称结论；`framework/45` 是探索性主线。因此，**A 在“仓库承诺了什么”上优先，B 在“仓库最成熟的物理语言是什么”上优先**。
4. **禁止把两者互相冒充**：不能说“TOE-SYLVA 是无热阻塞”，也不能说“TOE-SYLVA 证明了 Landau–Wilson 涌现”。前者把残余标签当机制，后者把探索性主线当已证结论。

### 2.5 与 CDSI 的比较：可检验性设计 vs 当前证据

| 维度 | TOE-SYLVA | CDSI |
|---|---|---|
| 显式定义 | 定义性弱涌现（Lean + TOE-62） | 无；涌现算子为 `empty_shell` |
| 控制参数 | 无（层指标/尺度不是力学控制参数） | 预张力/预应变、键保留概率 $p$、$k/r$；可定义 $Z,\Delta Z$ |
| 序参量 | 无 | $P_{\rm rigid}$、$N_0$、活动边比例（候选） |
| 临界指数/有限尺寸 | 无 | 未测；$L=4,8$，20 次实现；$\xi$ 未实测 |
| 证据等级 | C/探索 | M2 阴性；候选 |
| 可检验性设计 | 弱 | 较强（有控制参数、$p_c/\nu/\beta$ 的文献目标与负对照设计，但均未实测） |

这份比较可以消解两份草稿的表面冲突：main 上的旧稿说“CDSI 的涌现叙事在可检验性上更强”，本文说“CDSI 缺四件仪器”。两者都真，但指的是不同东西——**设计上的可检验性**（CDSI 有控制参数与负对照，强于 TOE-SYLVA 的定义）与**当前证据强度**（CDSI 的 M2 是阴性结果，尚未达到四件仪器的判据）。设计更强不等于证据已经成立。

> **保留的分歧（不合并掉）**：main 旧稿把 CDSI 的涌现类型写成“约束驱动的自组织 + 刚性渗流相变”，依据是 CDSI 已有控制参数、候选序参量与负对照设计；本文认为这只能叫“相变候选”，不能写成已成立的类型，依据是 M2 阴性、$L=4/8$、无指数测量。合并后的正文采用“候选”，旧稿的类型名保留在此，不删除。

因此，把 TOE 的“层化=涌现”词汇搬进 CDSI，不会增强 CDSI 的可检验性，反而会把一个可测的临界候选降格为定义性叙述；正确的借用是治理格式（对象、控制参数、序参量、判据、证伪条件），不是本体论。

### 2.6 可借用与不可借用

**可借用**：TOE-SYLVA 的治理纪律——声明分层（THEOREM/CLAIM/CONJECTURE）、负结果保留、勘误、`compile ≠ semantic verification`、`局部桥接 ≠ 本体吞并`（[`proof_status.md`](https://github.com/YIMENGLAOSHI/TOE-SYLVA/blob/270b165bfc45adeebfb2626030fdf5793f7aae31/framework/proof_status.md#L18-L21)、[`README.md`](https://github.com/YIMENGLAOSHI/TOE-SYLVA/blob/270b165bfc45adeebfb2626030fdf5793f7aae31/README.md#L63)）。CDSI 应借用这套“先登记、再证明、失败也保留”的格式，而不是借用它的本体论。

**不可借用**：

| 说法 | 判定 | 理由 |
|---|---|---|
| “TOE 仓库是涌现系统” | 不成立（C） | 显式定义只是定义性弱涌现，没有控制参数/序参量/临界指数 |
| “TOE 的涌现属于无热阻塞” | 仅残余标签（C） | 没有 $Z$、$\Delta Z$、等静性、边缘稳定性；仓库自己也没这么写 |
| “TOE 证明了 Landau–Wilson 涌现” | 不成立 | `framework/45` 是探索性主线；`framework/62` 明确撤回 1.0 全称结论 |
| “CDSI 与 TOE 共享同一本体” | 不成立 | 局部桥接不等于本体吞并；CDSI 是零温索网，TOE 是形式化研究纲领 |

**禁止表述**（旧稿原列，保留并补一条）：

- “TOE 仓库证明了时空从纠缠中涌现。”
- “CNF 的层化就是拓扑序。”
- “涌现已被形式化。”
- “因为不需要热能垒，所以它是无热阻塞涌现。”
- “CDSI 已经实现 athermal jamming。”（目前只能说“候选”；四件仪器未达判据。）

---

## 3. CDSI 当前状态诊断

### 3.1 文本基线：CDSI 到底说了什么

| 文本 | 原话/事实 | 含义 |
|---|---|---|
| [CHARTER](CHARTER.md#L3) | 第二层通用生成机制包括“约束、递归、**涌现**、拓扑转换、信息流动、反馈、自适应、跨尺度耦合” | “涌现”是机制名，不是已定义的理论对象 |
| [CHARTER](CHARTER.md#L7) | 十个算子包括“**涌现**”，每个算子要有输入、适用条件、输出、信息损失、验证标准 | 算子定义是空壳，但验证标准写得很高 |
| [operators.md](operators.md#L148-L160) | 涌现算子的适用条件：“系统规模足够大（热力学极限意义）”；验证：“序参量的标度跨越 ≥1.5 个数量级；不同初始条件产生一致的临界行为” | **CDSI 自己设了热力学极限与标度判据** |
| [operators.md](operators.md#L214) | 涌现：理论理解“临界慢化已解析”，实现“近临界模拟”为无，验证为无 | 只有解析口号，没有数值实现与验证 |
| [ROADMAP.md](ROADMAP.md#L195) | M2 储备池评测 → “**涌现（临界慢化）** + 耦合” | 把 M2 标成涌现 |
| [README](../README.md#L143) | 十个算子全部为 `empty_shell` | 与 ROADMAP 的“涌现”标签存在张力 |
| [M2 报告](M2_PHYSICAL_RESERVOIR_REPORT.md#L3) | “4 个工作点仅 1 个 MC_phys 略高于 MC_lin……所有 4 点 $q^*=1$……物理储备池**没有**表现出计算优势” | M2 是阴性结果 |

**结论**：CDSI 没有给出“我们属于 X 类涌现”的明确命题；它把“涌现”当作算子名和路线图标签。按仓库自己的 `operators.md`，涌现的验收标准是“热力学极限 + 序参量标度 ≥1.5 个数量级 + 不同初始条件一致”。这三条，M2 一条也没有。

### 3.2 模型事实：零温、有限 $N$、单次实现、没有用于临界判据的系综

| 事实 | 数值/代码位置 | 说明 |
|---|---|---|
| 零温 | `cdsi/mechanics.py` 静态求解；`cdsi/iphcs.py` 显式欧拉 + 阻尼，无噪声项 | 没有 Langevin 噪声、没有温度参数 |
| 单边约束 | `cdsi/iphcs.py` 的 `soft_tension` / `solve_static_soft` | 张力只拉不压；sigmoid 平滑 |
| M1 尺寸 | 三角格 $L=4,6,8$，$N=16,36,64$；$\mathrm{rank}(B)=2N-2$ | 有限尺寸，无外推（[verify_fractal_net.py](../scripts/verify_fractal_net.py#L124-L135)） |
| M2 尺寸 | $L=4$ 周期三角格，$N=16$，$E=48$ | 单晶格、单次实现（[iphcs.py](../cdsi/iphcs.py#L705-L740)） |
| M2 结果 | 4 个工作点，$q^*=1$；仅 1 点 MC 1.30 vs 1.00，其余更差 | 读出层没测到非线性（[M2 表](M2_PHYSICAL_RESERVOIR_REPORT.md#L37-L42)） |
| 刚性概率脚本 | $L=8$，$N=64$，25 个 $f$ 点，每点 20 次实现 | 有 20 次系综，但只有一个 $L$，无有限尺寸标度（[verify_fractal_net.py](../scripts/verify_fractal_net.py#L137-L152)） |

**重要更正**：用户说“无系综平均”，对 M2 动力学成立；对 `verify_fractal_net.py` 的键稀释刚性概率不成立——那里有 20 次独立实现。但 20 次、单一 $L=8$、无有限尺寸外推，仍不足以构成临界判据。本文不使用“完全无系综”这种过强表述，而写“**没有用于临界判据的系综**”。

### 3.3 四件必备仪器逐项检查

| 仪器 | 作用 | CDSI 现状 | 缺什么 | 后果 |
|---|---|---|---|---|
| **序参量** | 区分有序/无序相，给出可标度的宏观量 | 有“活动边比例”、$P_{\rm rigid}$ 等观测量；没有在对称群下变换的序参量，也没有把 $Z/\Delta Z$ 作为序参量做标度；没有磁化率/关联长度 | 序参量定义、共轭场、$\chi$、$\xi$ | 无法定义“相”，也无法做标度坍缩；“涌现”没有标量载体 |
| **系综** | 把单次实现提升为分布，给误差棒与自平均检验 | M2 单次实现；刚性脚本 20 次、单一 $L$；无初始条件/协议/无序的系综 | 多实现、多初始条件、多协议、误差分布 | 无法区分“普适临界”与“一次幸运的有限尺寸伪临界” |
| **热力学极限** | 把有限尺寸 rounding 与真实奇异性分开 | $N=16,36,64$；无 $L\to\infty$ 外推；无有限尺寸坍缩 | 至少 4 个 $L$、$1/L$ 外推、坍缩质量指标 | 有限尺寸效应可伪造“临界”；二维刚性渗流还有对数修正（[rg_literature](rg_literature.md#L139-L142)） |
| **普适类** | 把“像临界”提升为“属于某一类临界” | 没有测过 $\beta,\nu$；引用的 $\beta\approx0.18,\nu\approx1.21$ 是文献值，且仓库自己说 $\nu$ 应更新为 $1.1694(8)$（[rg_literature](rg_literature.md#L107-L109)） | 独立测量的指数、误差、跨格点族的普适性检验 | 不能声称“普适”；“临界”只是一次拟合 |

### 3.4 “涌现”退化成了什么意义上的说法

**弱涌现**（Bedau 1997）的标准定义是：宏观性质原则上可由微观规则推演，但不能由组分性质的简单聚合得到；推演需要模拟。按这个定义，**任何有非平凡宏观模式的元胞自动机都满足**——生命游戏、初等 CA 规则 110、甚至一个查表函数都可以被说成“涌现”。因此：

> 如果 CDSI 的“涌现”只意味着“局部规则产生了不容易一眼看出的宏观模式”，那么这个说法是**弱涌现意义上的描述**，不是科学主张。

要让它变成科学主张，至少要多给一样东西：

| 加法 | 得到的科学主张 | 对应范式 |
|---|---|---|
| 对称群 + 序参量 + 自由能非解析 | “CDSI 属于某普适类的对称破缺相变” | Landau–Wilson |
| 非平凡流形上的基态简并 + 长程纠缠 | “CDSI 具有拓扑序” | 拓扑序 |
| $Z,\Delta Z$ + 等静性 + 有限尺寸标度 | “CDSI 实现了一个无热刚性/jamming 转变” | 无热阻塞 |
| 任务 + 误差界 + 预测压缩 | “CDSI 的宏观描述在任务上优于微观描述” | TOE-62 式弱涌现 |

CDSI 目前四条都没有。因此“CDSI 是涌现的”在可证伪性上等同于“CDSI 的仿真会动”。**反证测试**：请 CDSI 给出一个观测，如果它不出现，就撤回“涌现”主张。仓库目前给不出这样的观测；`operators.md` 给的“1.5 个数量级”与“不同初始条件一致”是唯一可操作的门槛，但 M2 没有执行。

### 3.5 内部矛盾：ROADMAP 的“涌现”标签 vs M2 阴性结果

- ROADMAP 把 M2 标为“涌现（临界慢化）”（[ROADMAP.md](ROADMAP.md#L195)）。
- M2 报告说 4 个工作点 $q^*=1$，物理储备池没有计算优势（[M2 报告](M2_PHYSICAL_RESERVOIR_REPORT.md#L3)）。
- M2 报告自己分析：$L=4$ 三角格 $z=6$，远超刚性渗流临界 $z_c\approx3.8$（报告值；Maxwell 基准为 $2d=4$），结构“完全刚性”，非线性被稀释（[M2 报告](M2_PHYSICAL_RESERVOIR_REPORT.md#L77-L82)）。

这不是“接近成功”，而是**路线图标签与实验结论相反**。如果 M2 要保留“涌现”标签，至少要先证明临界慢化；M2 没有测 $\tau$、没有测 $\xi$、没有测 $\beta/\nu$，只测了 IPC 与 $q^*$。因此 ROADMAP 的“涌现”应降级为“待验证的临界性假设”，而不是既成事实。

### 3.6 它指向什么：分类判断

| 范式 | 判断 | 理由 |
|---|---|---|
| 对称破缺 | **不属于** | 没有对称群 $G\to H$、没有局域序参量、没有自由能；索网是准静态力学网络（当前是规则三角格），不是热相变 |
| 拓扑序 | **不属于** | 没有量子基态、没有长程纠缠、没有拓扑简并；$b_1$ 是图论/同调计数，不是拓扑序 |
| 无热阻塞 | **最接近，但尚未达到** | 零温、单边约束、几何配位数为天然语言；但缺 $Z/\Delta Z$ 扫描、等静性、边缘稳定性、有限尺寸标度、系综 |
| 弱涌现/描述性 | **当前实际所在** | 只有“有限网络产生了不容易一眼看出的模式”，任何 CA 都满足 |

**一句话**：CDSI 现在**指向无热阻塞**，但**不是**无热阻塞；它只是站在门口，手里没有 $Z$、$\Delta Z$ 和标度坍缩。把它说成“涌现”，目前只是在弱涌现意义上说“仿真有复杂模式”。

---

## 4. 两条互斥的路线

### 4.1 路线 A：加温度、加系综，成为真正的统计力学对象

**做法**：把确定性动力学换成热涨落动力学，例如

$$
M\ddot u+\gamma M\dot u+f_{\rm int}(u)=f_{\rm ext}(t)+\eta(t),
\qquad
\langle \eta_i(t)\eta_j(t')\rangle=2\gamma k_BT M\,\delta_{ij}\delta(t-t').
$$

或在过阻尼极限下用 Langevin/MCMC 采样 Gibbs 分布。

**必须补的物理与数值**：

| 编号 | 要求 | 原因 |
|---|---|---|
| A1 | 正则化软模：加弯曲刚度 $\kappa_b$、边界约束或 confinement | tension-only 网络的松弛边能量为零，沿软模方向势能平坦，Gibbs 测度可能不可归一；不加正则化，“平衡采样”没有定义 |
| A2 | 平衡采样：MCMC/Langevin、自相关时间、有效样本数 | 近临界 $\tau\sim\xi^z$，临界慢化让采样成本爆炸 |
| A3 | 系综平均：无序、初始条件、协议、边界条件 | 单次实现不能给误差棒，也不能检验自平均 |
| A4 | 重做 M2 数值 | 热噪声会改变活动边集合、$q^*$、MC；原确定性结果不能直接当 $T\to0$ 极限 |
| A5 | 测热力学量：比热、响应函数（磁化率类比）、涨落-耗散、自由能 | 没有这些，就不能说“统计力学对象” |

**代价**：

- **新物理**：弯曲刚度/约束不是现有 M1 模型的一部分；加进去会改变刚性判据与临界行为。
- **新代码**：Langevin/MCMC、平衡检测、自相关分析、误差传播，全部要新写。
- **旧数值得重做**：M2 的 4 个工作点、IPC 谱、$q^*$ 不能直接复用。
- **可能没有相变**：加温度不一定得到热相变；jamming 在 $T>0$ 可能只是 crossover，热涨落会把 $T=0$ 的尖锐转变抹圆。要证明“真统计力学对象”，还得证明自由能非解析或至少证明明确的 crossover 标度。
- **计算成本**：近临界临界慢化 + 多实现 + 多尺寸，成本远高于现有 M2。

**收益**：

- 可以使用 Landau–Wilson/热 jamming 的语言，只要真的测了序参量、$\chi$、$\xi$、临界指数。
- 可以与真实索网的热涨落、阻尼、温漂对接；对硬件叙事更自然。
- 可以把“临界慢化”从口号变成可测的 $\tau(T)$。

**什么时候选 A**：研究对象是**真实索网/硬件**，或者研究问题本身包含热涨落、退火、温漂、平衡统计；并且愿意接受“可能没有尖锐相变，只有 crossover”的结果。

### 4.2 路线 B：明确站进无热阵营，接受 athermal jamming 的判据

**做法**：保持 $T=0$、准静态；删掉所有带温度的语言；把控制参数改成几何量：

- 预张力/预应变 $\varepsilon_{\rm pre}$，或键保留概率 $p$；
- 几何配位数 $Z_{\rm geo}=2E/N$，活动配位数 $Z_{\rm act}=2E_{\rm act}/N$；
- 冗余度 $\Delta Z=Z-Z_c$，其中 $Z_c=2d$（周期）或 $2d-d(d+1)/N$（自由边界）；
- 等静性：$N_0,N_s$；边缘稳定性：软模密度、低频态密度；
- 临界指数：$\beta,\nu$（以及可能的 $\gamma$），用有限尺寸标度测。

**验收判据**（建议直接写进 M3 的预注册）：

| 编号 | 判据 | 具体门槛 |
|---|---|---|
| B1 | 协议固定 | 准静态应变步 + 能量最小化；注明边界条件、初始态、松弛准则 |
| B2 | 配位数 | 同时报告 $Z_{\rm geo}$ 与 $Z_{\rm act}$；给出 $Z_c$ 的边界修正 |
| B3 | 等静性 | 报告 $N_0,N_s$；在阈值附近检验 $N_0,N_s\to0$ 或全拉自应力态 |
| B4 | 边缘稳定性 | 低频态密度、软模参与比；检验 $\Delta Z\to0$ 时软模增殖 |
| B5 | 有限尺寸标度 | $L\in\{8,12,16,24,32,48,64\}$，至少 4 个 $L$ 入坍缩，跨 ≥1.5 个数量级 |
| B6 | 系综 | 每个 $(L,p)$ ≥200 次独立实现；报告 $P_{\rm rigid}$ 与误差 |
| B7 | 指数稳定性 | 剔除任一 $L$ 后 $\beta,\nu$ 漂移 <2σ；报告拟合区间与 $S$ 指标（Bhattacharjee–Seno 坍缩指标） |
| B8 | 负对照 | 完美方格 $z=4$ 作负对照；过约束三角格作正对照；检验协议依赖与对数修正 |

仓库里已经有可直接搬用的模板：[network_hole_theory.md](network_hole_theory.md#L529-L547) 的 N1–N6（generic 三角格、$p\in[0.55,0.75]$、$L$ 扫描、$P_{\rm rigid}$、≥200 次实现、方格负对照、对数修正比较）。这份模板比 M2 的“4 个工作点”严格得多，应该优先执行。

**代价**：

- **放弃所有带温度的语言**：不能再说“退火”“热噪声”“Boltzmann”“热力学相变”“临界慢化是热涨落造成的”。可以说“弛豫/雪崩/边缘稳定性”，但不能偷换。
- **接受协议依赖**：jamming 是协议依赖的；换制备历史可能换临界点。必须报告协议，不能宣称“绝对普适”。
- **大规模数值**：$L$ 到 64、≥200 次实现、多个 $p$ 点，计算量远大于 M2；但都是纯算力，不需要新物理。
- **二维对数修正**：$d=2$ 是刚性转变的上临界维度，纯幂律拟合可能给出错误指数；必须做幂律 vs 对数修正的模型比较（[rg_literature](rg_literature.md#L139-L142)）。
- **可能失败**：如果 $P_{\rm rigid}$ 不坍缩、$Z_c$ 不收敛、软模不增殖，就必须承认“没有临界性”，不能反复调参救结论。

**收益**：

- 与现有代码的物理本体一致：零温、单边约束、准静态、几何配位；不需要弯曲刚度。
- 可以直接回答 M2 的失败原因：$z=6$ 远离临界；三角格 $z=6p$，$p_c\approx0.6602$ 对应 $z\approx3.96$，把键稀释到 $z\approx4$，或扫描预张力使活动配位数接近 $Z_c$。
- 可以得到一个**可证伪**的涌现主张：$Z_c$、$\Delta Z$、$P_{\rm rigid}$ 坍缩、$\beta,\nu$；失败就撤回。
- 与仓库已有的 `network_hole_theory` 的 N1–N6 协议兼容，边际成本最低。

**什么时候选 B**：研究对象是**数值模型/零温索网**；或者当前目标是先把“涌现”变成可证伪主张，而不是先做热力学。

### 4.3 选择建议与判据

**建议：先走路线 B。** 理由按优先级：

1. **本体一致**：CDSI 现有模型就是 $T=0$、无噪声、准静态；B 不需要新物理，A 需要弯曲刚度/约束。
2. **成本最低**：B 的验收协议已经在仓库里（N1–N6），A 要新写 Langevin/MCMC/平衡分析。
3. **可证伪性最强**：B 的失败模式很清楚——不坍缩、$Z_c$ 不收敛、软模不增殖；A 的失败模式容易被“热涨落抹圆”解释掉。
4. **不欠旧账**：B 不需要重做 M2 的 IPC 数值；A 必须重做，而且旧结果不能当 $T\to0$ 极限。

**决策判据**：

| 判据 | 选 A | 选 B |
|---|---|---|
| 研究对象 | 真实索网/热涨落/硬件 | 数值模型/零温索网 |
| 语言一致性 | 保留“温度/退火/Boltzmann/自由能” | 保留“$Z/\Delta Z$/等静/边缘稳定” |
| 可证伪观测 | $\chi$ 发散、$\xi$ 发散、自由能非解析 | $P_{\rm rigid}$ 坍缩、$Z_c$ 收敛、软模增殖 |
| 成本 | 高（新物理 + 新代码 + 重做数值） | 中（纯算力 + 预注册协议） |
| 风险 | 加温度后没有尖锐相变 | 调不到临界，或二维对数修正破坏纯幂律 |

**禁止的混用**：

- 选 B，就不能说“热力学相变”“退火”“Boltzmann”“临界慢化是热涨落”。
- 选 A，就不能在没有 $T\to0$ 极限、没有 jamming 相图的情况下把结果叫“athermal jamming”。
- 两条路线可以**先后**做（先 B 建立零温基线，再 A 加热涨落），但不能在同一套数值上**同时**宣称两种语言；那不是“统一”，是范畴混淆。

### 4.4 每条路线完成后可以说什么

| 阶段 | 可以说 | 不可以说 |
|---|---|---|
| 现在 | “CDSI 在有限零温网络上观察到复杂模式；这是一个待检验的临界性假设” | “CDSI 是涌现的”“CDSI 实现了 jamming” |
| B 的 B1–B4 完成 | “CDSI 接近等静/边缘稳定，$Z_{\rm act}$ 与软模结构有候选临界行为” | “已经证明普适类” |
| B 的 B5–B8 完成 | “CDSI 实现了一个无热刚性转变，临界指数为 $\beta,\nu$，与某普适类一致/不一致” | “热力学相变”“温度驱动的涌现” |
| A 的 A1–A5 完成 | “CDSI 的热 jamming/刚性 crossover 在 $T>0$ 下有某某标度；自由能是否非解析仍需证明” | “零温 athermal jamming”（除非另做 $T\to0$ 极限） |

---

## 5. 文献核验

### 5.1 核验方法

- 主用 **Crossref REST API**（`api.crossref.org/works/{DOI}` 与 `query.bibliographic`），逐条比对题名、作者、刊名、卷、页/文章号、年份、DOI。
- **OpenAlex** 与 **arXiv API** 在本次核验中多次返回 HTTP 429（共享出口 IP 限流），因此没有把所有 arXiv ID 都独立复核；凡只依赖仓库转引的 arXiv 条目，本文标注“转引/未独立核验”。
- Crossref 只核验**元数据**，不核验论文结论与数值。本文没有把“Crossref 通过”写成“结论正确”。

### 5.2 已核验的关键文献

| 用途 | 文献 | 核验结果 |
|---|---|---|
| Jamming 相图（$T$-$\phi$-$\Sigma$） | O'Hern, Silbert, Liu & Nagel, *Jamming at zero temperature and zero applied stress: The epitome of disorder*, Phys. Rev. E **68**, 011306 (2003)（作者串更正见 §5.3 第 1 条） | DOI `10.1103/PhysRevE.68.011306`；卷 68；页 011306；2003 已核验 |
| 无摩擦随机堆积 | O'Hern, Langer, Liu & Nagel, *Random packings of frictionless particles*, Phys. Rev. Lett. **88**, 075507 (2002) | DOI `10.1103/PhysRevLett.88.075507`；卷 88；页 075507；2002 已核验 |
| Jamming 概念 | Liu & Nagel, *Jamming is not just cool any more*, Nature **396**, 21–22 (1998) | DOI `10.1038/23819`；卷 396；页 21–22；1998 已核验 |
| Jamming 综述/等静性 | van Hecke, *Jamming of soft particles: geometry, mechanics, scaling and isostaticity*, J. Phys.: Condens. Matter **22**, 033101 (2010) | DOI `10.1088/0953-8984/22/3/033101`；卷 22；页 033101；2010 已核验 |
| Maxwell 计数 | Maxwell, *On the calculation of the equilibrium and stiffness of frames*, Phil. Mag. **27**, 294–299 (1864) | DOI `10.1080/14786446408643668`；卷 27；页 294–299；1864 已核验 |
| Maxwell–Calladine | Calladine, *Buckminster Fuller's “Tensegrity” structures and Clerk Maxwell's rules for the construction of stiff frames*, Int. J. Solids Struct. **14**, 161–172 (1978) | DOI `10.1016/0020-7683(78)90052-5`；卷 14；页 161–172；1978 已核验 |
| Pebble game / 刚性渗流 | Jacobs & Thorpe, *Generic rigidity percolation: The pebble game*, Phys. Rev. Lett. **75**, 4051–4054 (1995) | DOI `10.1103/PhysRevLett.75.4051`；卷 75；页 4051–4054；1995 已核验 |
| 2D 刚性渗流 | Jacobs & Thorpe, *Generic rigidity percolation in two dimensions*, Phys. Rev. E **53**, 3682–3693 (1996) | DOI `10.1103/PhysRevE.53.3682`；卷 53；页 3682–3693；1996 已核验 |
| 等静相变 | Moukarzel, *Isostatic phase transition and instability in stiff granular materials*, Phys. Rev. Lett. **81**, 1634–1637 (1998) | DOI `10.1103/PhysRevLett.81.1634`；卷 81；页 1634–1637；1998 已核验 |
| 刚性 vs 连通渗流 | Moukarzel & Duxbury, *Comparison of rigidity and connectivity percolation in two dimensions*, Phys. Rev. E **59**, 2614–2622 (1999) | DOI `10.1103/PhysRevE.59.2614`；卷 59；页 2614–2622；1999 已核验 |
| 方格负对照 | Ellenbroek & Mao, *Rigidity percolation on the square lattice*, EPL **96**, 54002 (2011) | DOI `10.1209/0295-5075/96/54002`；卷 96；页 54002；2011 已核验 |
| 软模/边缘稳定性 | Wyart, Nagel & Witten, *Geometric origin of excess low-frequency vibrational modes in weakly connected amorphous solids*, EPL **72**, 486–492 (2005) | DOI `10.1209/epl/i2005-10245-5`；卷 72；页 486–492；2005 已核验 |
| 边缘稳定性约束力分布 | Wyart, *Marginal stability constrains force and pair distributions at random close packing*, Phys. Rev. Lett. **109**, 125502 (2012) | DOI `10.1103/PhysRevLett.109.125502`；卷 109；页 125502；2012 已核验 |
| 软点/剪切无序 | Manning & Liu, *Vibrational modes identify soft spots in a sheared disordered packing*, Phys. Rev. Lett. **107**, 108302 (2011) | DOI `10.1103/PhysRevLett.107.108302`；卷 107；页 108302；2011 已核验 |
| 近等静软模 | Mao, Xu & Lubensky, *Soft modes and elasticity of nearly isostatic lattices: randomness and dissipation*, Phys. Rev. Lett. **104**, 085504 (2010) | DOI `10.1103/PhysRevLett.104.085504`；卷 104；页 085504；2010 已核验 |
| 临界配位格点综述 | Lubensky, Kane, Mao, Souslov & Sun, *Phonons and elasticity in critically coordinated lattices*, Rep. Prog. Phys. **78**, 073901 (2015)；勘误 **78**, 109501 | DOI `10.1088/0034-4885/78/7/073901`；卷 78；页 073901；2015 已核验；勘误 DOI `10.1088/0034-4885/78/10/109501` 已核验 |
| 等静格点的拓扑边界模 | Kane & Lubensky, *Topological boundary modes in isostatic lattices*, Nature Physics **10**, 39–45 (2014) | DOI `10.1038/nphys2835`；卷 10；页 39–45；2014 已核验 |
| 硬粒子堆积 | Torquato & Stillinger, *Jammed hard-particle packings: From Kepler to Bernal and beyond*, Rev. Mod. Phys. **82**, 2633–2672 (2010) | DOI `10.1103/RevModPhys.82.2633`；卷 82；页 2633–2672；2010 已核验 |
| Jamming 综述章 | Liu, Nagel, van Saarloos & Wyart, *The jamming scenario—an introduction and outlook*, in *Dynamical Heterogeneities in Glasses, Colloids, and Granular Media*, pp. 298–340 (Oxford UP, 2011) | DOI `10.1093/acprof:oso/9780199691470.003.0009`；页 298–340；2011 已核验 |
| 拓扑序 | Wen, *Topological orders in rigid states*, Int. J. Mod. Phys. B **4**, 239–271 (1990) | DOI `10.1142/S0217979290000139`；卷 4；页 239–271；1990 已核验 |
| 拓扑简并 | Wen & Niu, *Ground-state degeneracy of the fractional quantum Hall states in the presence of a random potential and on high-genus Riemann surfaces*, Phys. Rev. B **41**, 9377–9396 (1990) | DOI `10.1103/PhysRevB.41.9377`；卷 41；页 9377–9396；1990 已核验 |
| 拓扑序综述 | Wen, *Colloquium: Zoo of quantum-topological phases of matter*, Rev. Mod. Phys. **89**, 041004 (2017) | DOI `10.1103/RevModPhys.89.041004`；卷 89；页 041004；2017 已核验 |
| 拓扑序对称性原理 | Nussinov & Ortiz, *A symmetry principle for topological quantum order*, Ann. Phys. **324**, 977–1057 (2009) | DOI `10.1016/j.aop.2008.11.002`；卷 324；页 977–1057；2009 已核验 |
| 拓扑纠缠熵 | Levin & Wen, *Detecting topological order in a ground state wave function*, Phys. Rev. Lett. **96**, 110405 (2006) | DOI `10.1103/PhysRevLett.96.110405`；卷 96；页 110405；2006 已核验 |
| 拓扑纠缠熵 | Kitaev & Preskill, *Topological entanglement entropy*, Phys. Rev. Lett. **96**, 110404 (2006) | DOI `10.1103/PhysRevLett.96.110404`；卷 96；页 110404；2006 已核验 |
| 超越 LGW | Senthil, Balents, Sachdev, Vishwanath & Fisher, *Quantum criticality beyond the Landau-Ginzburg-Wilson paradigm*, Phys. Rev. B **70**, 144407 (2004) | DOI `10.1103/PhysRevB.70.144407`；卷 70；页 144407；2004 已核验 |
| Wilson RG | Wilson, *Renormalization group and critical phenomena. I.*, Phys. Rev. B **4**, 3174–3183 (1971) | DOI `10.1103/PhysRevB.4.3174`；卷 4；页 3174–3183；1971 已核验 |
| 有限尺寸标度 | Fisher & Barber, *Scaling theory for finite-size effects in the critical region*, Phys. Rev. Lett. **28**, 1516–1519 (1972) | DOI `10.1103/PhysRevLett.28.1516`；卷 28；页 1516–1519；1972 已核验 |
| 弱涌现 | Bedau, *Weak emergence*, Noûs **31**(S11), 375–399 (1997) | DOI `10.1111/0029-4624.31.s11.17`；卷 31；页 375–399；1997 已核验 |
| More is different | Anderson, *More is different*, Science **177**, 393–396 (1972) | DOI `10.1126/science.177.4047.393`；卷 177；页 393–396；1972 已核验 |
| RG 教材 | Goldenfeld, *Lectures on Phase Transitions and the Renormalization Group*, CRC Press (1992/2018) | DOI `10.1201/9780429493492`；2018 版 已核验 |
| 统计物理教材 | Cardy, *Scaling and Renormalization in Statistical Physics*, Cambridge UP (1996) | DOI `10.1017/CBO9781316036440`；1996 已核验 |

### 5.3 无法核实或存在作者/标题偏差的条目

这一小节是本文最重要的“反造假”部分。以下条目**没有**被写成已核验事实：

1. **用户给出的“O'Hern–Langer–Liu–Nagel jamming 相图”作者串有偏差。**  
   - 含 Langer 的是 **2002** 年 PRL **88**, 075507 的 *Random packings of frictionless particles*（O'Hern, Langer, Liu & Nagel）。  
   - 真正给出 $T$-$\phi$-$\Sigma$ jamming 相图的 **2003** 年 PRE **68**, 011306 作者是 **O'Hern, Silbert, Liu & Nagel**，**没有 Langer**。  
   本文把两者分开引用；把 Langer 写进 2003 相图论文的作者串，是作者错误。

2. **“Muller/Manning/Liu”的精确条目未能通过 Crossref 检索确认。**  
   我检索了 `"Force chains and marginal stability in disordered solids"`、`Muller + Manning + Liu` 等组合，没有找到与题名、作者、卷页同时匹配的记录；arXiv API 又返回 429。为避免编造，本文**不以该未核实条目作为论据**，改用可核验的 Manning & Liu 2011（软点）、Wyart 2012（边缘稳定性约束力分布）、Wyart–Nagel–Witten 2005（软模几何起源）、Mao–Xu–Lubensky 2010（近等静软模）来支撑“边缘稳定性”这条线。  
   如果用户手上有该文的准确 DOI/arXiv ID，应以那一条为准；本文不替它补作者或卷页。

3. **“A critical look at the jamming transition”未能核验。**  
   以该题名检索 Crossref 没有匹配；PRL **107**, 108303 的实际记录是 Dijksman 等人的 *Jamming, yielding, and rheology of weakly vibrated granular media*，不是 Manning & Liu。可核验的 Manning & Liu 合作是 PRL **107**, 108302（软点）。因此本文不使用“A critical look…”这个题名，避免张冠李戴。

4. **Landau 1937 原文没有 DOI。**  
   Landau, *On the theory of phase transitions*, Zh. Eksp. Teor. Fiz. **7**, 19–32 (1937) 是经典原始文献，但本次无法用 Crossref 核验其 DOI/卷页；本文只把它作为历史出处，具体公式与判据以 Landau & Lifshitz *Statistical Physics, Part 1*（3rd ed., Pergamon, 1980, §147）为准。该书在 Crossref 只有分章记录，本文没有逐节核验 §147 的页码，标注“部分核验”。

5. **仓库内部有两处 DOI 链接在 Crossref 返回 404，另有一处公式不一致。**  
   [M1_SYMBOL_CONTRACT.md](M1_SYMBOL_CONTRACT.md#L41) 引用 `10.1103/PhysRevB.33.6194` 与 `10.1103/PhysRevB.51.5534`，Crossref 对这两个 DOI 返回 404；此外 [M1_SYMBOL_CONTRACT.md](M1_SYMBOL_CONTRACT.md#L23-L24) 的自由边界 $Z_c=2d-2/N$ 与 [network_hole_theory.md](network_hole_theory.md#L417-L430) 的等静条件 $E=2V-3$（即 $Z_c=4-6/N$）不一致。本文按 Maxwell–Calladine 标准计数采用后者；仓库内引用需单独修。

6. **arXiv ID 未全部独立复核。**  
   `docs/rg_literature.md` 中的部分 arXiv ID（如 `2507.00741`、`2210.06271`、`2301.07614`、`2407.14586`）在本次环境中因 arXiv API 429 未能逐条打开；本文只把它们当作“仓库转引”，不写成“已由本文核验”。其中与本文直接相关的 Javerzat & Notarmuzi 2026 的 DOI 已由 Crossref 核验（`10.1103/sv88-j2wj`，PRX **16**, 031032），但其数值 $p_c=0.6602741(4)$、$\nu=1.1694(8)$ 是仓库转引，本文未独立复算。

### 5.4 可复现的核验命令

```bash
# 单条 DOI 元数据
curl -s "https://api.crossref.org/works/10.1103/PhysRevE.68.011306" \
  | jq '.message | {title, author, container-title, volume, page, issued, DOI}'

# 按题名检索（示例）
curl -s "https://api.crossref.org/works?query.bibliographic=Jamming%20at%20zero%20temperature%20and%20zero%20applied%20stress&rows=3" \
  | jq '.message.items[] | {title, DOI, volume, page, issued}'
```

核验日期 2026-12-20；出口 IP 对 OpenAlex/arXiv 有限流，Crossref 可用。

---

## 6. 结论

1. **分类**：CDSI 不属于对称破缺，也不属于拓扑序；它最接近**无热阻塞/刚性渗流**，但尚未满足 athermal jamming 的判据。它当前的“涌现”是**弱涌现意义上的描述**，不是科学主张。
2. **缺口**：四件仪器——序参量、系综、热力学极限、普适类——没有一件达到判据（序参量与系综只有部分材料）；此外还缺协议固定、负对照、误差棒与预注册。缺了这些，“涌现”退化成“仿真有复杂模式”，任何有非平凡宏观模式的元胞自动机都满足。
3. **指向**：CDSI 现在指向一个**有限尺寸、零温、以单次实现为主的索网动力学**（M2 为单次；刚性脚本仅 20 次、单一 $L$）；要把它变成科学对象，只有两条互斥路线。**建议先走 B（无热阵营）**：用 $Z$、$\Delta Z$、等静性、边缘稳定性、有限尺寸标度，把“涌现”变成可证伪的刚性转变主张。若研究对象是真实索网的热涨落，则另建 A（加温度加系综），并接受“可能只有 crossover、且原有数值得重做”的代价。
4. **TOE 对照**：按显式定义，TOE-SYLVA 的涌现是**定义性弱涌现**；按主线机器，它最接近 **Landau–Wilson 临界现象 + EFT + 信息论/因果涌现**，拓扑序只作为凝聚态专题，无热阻塞没有作为自身范式。两者分属定义层与机制层，不能互相冒充；`framework/62` 的审计与 `framework/09` 的负结果支持本文的立场：**先给判据，再谈涌现**。

---

*本文所有“无法核实”的条目均已显式标注；没有为了凑结论补作者、卷页或 DOI。*
