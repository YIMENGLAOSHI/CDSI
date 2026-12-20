# TOE-SYLVA 未完成项：开放猜想清单

> **对象**：`YIMENGLAOSHI/TOE-SYLVA` @ `270b165`（只读）。
> **来源**：[`toe_repo_reading.md`](toe_repo_reading.md) 的 H1–H7、V1–V8，以及 [`toe_sylva_claim_audit.md`](toe_sylva_claim_audit.md) 暴露的未闭合部分。
> **文献口径**：2022–2026 为主，OpenAlex 相关度检索（`from_publication_date:2022-01-01`）与 arXiv API 交叉；只引用检索到的真实条目，给标题、年份、DOI/arXiv。Zenodo 等非同行评议条目**不作为“已解决”证据**，仅在必须说明“存在此类预印本”时标注。
> **检索限制**：H3、O4 两项查询遇到 HTTP 429，未取得结果，已在该条目标注；不编造替代文献。
> **结论先行**：18 个条目中，**7 条可落成开放猜想**，**6 条已被部分解决**，**0 条被完全解决**，**5 条因定义不清无法成题**。

---

## A. 开放猜想（按可检验性与计算成本排序）

### A1. E10 的 41 个定理在固定工具链下能否全部编译

| 项 | 内容 |
|---|---|
| 指涉对象 | `SYLVA_ReplicatorCore.lean`（3 定理）、`SYLVA_CHSHCore.lean`（2）、`SYLVA_Causality.lean`（14）、`PhysicalChemistry/ReactionNetwork.lean`（22），共 41 条 |
| TOE-SYLVA 锚点 | `README.md:34-37`；四模块 `:17`/`:16`/`:72`/`:21-27` |
| 文献依据 | 《Formalization of physics index notation in Lean 4》，arXiv:2411.07667（2024）；《Formalizing chemical physics using the Lean theorem prover》，Digital Discovery，DOI:10.1039/d3dd00077j（2024） |
| 与已有工作的差别 | 上述工作形式化的是物理记号与化学物理；本条要判定的是一个**已有代码库**的 41 条定理能否在公开工具链下编译，并核对 4 条本地 axiom 是否进入依赖 |
| 可证伪判据 | 观测量：`lake build` 退出码与 `#print axioms` 输出；阈值：41/41 编译通过、4 条本地 axiom 均不出现；尺度：四个模块、单次构建 |
| 所需计算/实验 | 安装 elan + Lean 4 + 固定 mathlib commit，`lake build` 四模块，批量 `#print axioms` |
| 被推翻会怎样 | 任一模块编译失败：E10 从“真证明”降为“未验证代码”；若依赖本地 axiom：降为“公理假设”，“已核实”表述必须撤回 |

### A2. 3.91% 的诚实证明率是否夹带千禧年 axiom

| 项 | 内容 |
|---|---|
| 指涉对象 | 22,328 条手工定理对 260 条 axiom 的依赖闭包，重点是 6 条千禧年相关声明 |
| TOE-SYLVA 锚点 | `framework/paper/main.pdf` 第 1 页；`sylva-compile-baseline/README.md:34` |
| 文献依据 | 《Where Formal Libraries Spend Their Axioms: A Cross-Foundation Measurement》，Zenodo，DOI:10.5281/zenodo.21769846（2026，非同行评议，仅作方法参照）；《zkPi: Proving Lean Theorems in Zero-Knowledge》，DOI:10.1145/3658644.3670322（2024） |
| 与已有工作的差别 | 现有工作测量公理分布或做零知识证明；本条要求对单一语料做**逐定理可达性**统计，并给出千禧年 axiom 的污染比例 |
| 可证伪判据 | 观测量：依赖千禧年 axiom 的定理数 / 22,328；阈值：>0 即 3.91% 口径需重报，>5% 则“诚实”表述不成立；尺度：全手工语料 |
| 所需计算/实验 | Lean 环境批量 `#print axioms`，或静态 import/axiom 图可达性分析 |
| 被推翻会怎样 | 若比例 >5%，E8 从“引用外部结果”降为“口径不成立”，证明率需重算 |

### A3. 全库 22,453 个 lean 的实际可编译比例

| 项 | 内容 |
|---|---|
| 指涉对象 | `sylva_formalization/` 全库，而非 3,172 个非 mathlib 子集 |
| TOE-SYLVA 锚点 | `sylva-compile-baseline/README.md:23,27,31` |
| 文献依据 | 《Growing Mathlib: maintenance of a large scale mathematical library》，DOI:10.1007/978-3-032-07021-0_4（2025） |
| 与已有工作的差别 | 现有基线只测“可判定子集”，并把 mathlib 依赖标为无法验证；本条要求固定 toolchain 后的**全库**构建率 |
| 可证伪判据 | 观测量：`lake build` 成功文件数 / 22,453；阈值：≥90% 才可称“可构建语料”，<50% 则“可判定子集”结论不可外推；尺度：全库 |
| 所需计算/实验 | 构建 mathlib 缓存；CI 全量构建；按模块统计失败原因 |
| 被推翻会怎样 | 若成功率 <50%，E6 的“3,158 个空文件 + 8/8 失败”只能描述子集，不能代表全库 |

### A4. 论文 09 的 `1/ln(1/t)` 振幅是否稳健

| 项 | 内容 |
|---|---|
| 指涉对象 | `R = −(105/32A) t⁻²/ln(1/t)` 的对数振幅 |
| TOE-SYLVA 锚点 | `papers/数学基础强化_系列/09_…md:12,35` |
| 文献依据 | 《Revisiting the logarithmic corrections to the black hole entropy》，JHEP，DOI:10.1007/jhep07(2025)058（2025）；《Ruppeiner geometry of the RN-AdS black hole using shadow formalism》，DOI:10.1016/j.nuclphysb.2022.115698（2022） |
| 与已有工作的差别 | 文献主要给黑洞熵的对数系数与 Ruppeiner 几何的相变结构；本条要求的是**热力学曲率在 α=0 时的对数振幅**及其度规独立性 |
| 可证伪判据 | 观测量：2D Ising 与一个平均场模型的 `R` 拟合振幅；阈值：相对误差 ≤5%，且三种度规给出的振幅差 ≤10%；尺度：解析 + 数值 |
| 所需计算/实验 | 重算 Weinhold/Ruppeiner/几何曲率，拟合 `1/ln` 项，做度规变换对照 |
| 被推翻会怎样 | 若振幅随度规改变或误差 >20%，U5 从“方法范例”降为“单例巧合”，不得再作为 IF3 的方法依据 |

### A5. CNF 因果锥是否拟等距于 MERA 因果锥

| 项 | 内容 |
|---|---|
| 指涉对象 | CNF 因果锥图与 MERA 因果锥（离散双曲空间）的距离失真 |
| TOE-SYLVA 锚点 | `papers/数学基础强化_系列/19_…md:42`（猜想 6.1）；`framework/26_holographic_principle.md:17` |
| 文献依据 | 《Revisiting Optimized Path Integrals in Holography: MERA or EMERA?》，arXiv:2612.25466（2026）；《Entanglement = Geometry, kernel-checked: the MERA causal cone is a discrete hyperbolic space》，DOI:10.5281/zenodo.24045806（2026，非同行评议） |
| 与已有工作的差别 | 现有工作要么检查 MERA 锥的双曲性，要么比较 MERA/EMERA 路径积分；本条要求的是**CNF 锥**与 MERA 锥之间的有界畸变映射，并给出常数 |
| 可证伪判据 | 观测量：距离比 `d_CNF/d_MERA` 的上确界 K；阈值：K≤2 且不随层数增长；尺度：≥5 层、两种分支度 |
| 所需计算/实验 | 构造 CNF 因果锥；最短路；拟合拟等距常数；换分支度复测 |
| 被推翻会怎样 | K 无界或随层数增长：猜想 6.1 证伪，IF2 全息半降为 D |

### A6. CNF 层间压缩是否构成半群意义的 RG

| 项 | 内容 |
|---|---|
| 指涉对象 | 块变换 `R_b` 的半群性 `R_b∘R_b' = R_bb'` 与不动点 |
| TOE-SYLVA 锚点 | `framework/109_renormalization_group_cnf.md:23`（Postulate） |
| 文献依据 | 《Network renormalization》，Nature Reviews Physics，DOI:10.1038/s42254-025-00817-5（2025） |
| 与已有工作的差别 | 网络 RG 已用于度分布/配置模型；本条针对 CNF 的“层间信息压缩”，要求可迭代变换与不动点，而不是一次粗粒化 |
| 可证伪判据 | 观测量：半群误差与不动点漂移；阈值：`R_b∘R_b'` 与 `R_bb'` 的可观测量差 <1%，不动点处 3 层漂移 <1%；尺度：3–5 层 |
| 所需计算/实验 | 定义 `R_b`；数值迭代；测可观测量漂移；找不动点 |
| 被推翻会怎样 | 半群性不成立：H2 的“RG”只是粗粒化，IF2 的 RG 半从 C 降为 D |

### A7. min-cut 熵界能否在 Lean 中无公理形式化

| 项 | 内容 |
|---|---|
| 指涉对象 | 有限图上 `S(A) ≤ \|∂cut A\|·log χ` 的形式化 |
| TOE-SYLVA 锚点 | `papers/数学基础强化_系列/19_…md:37,63,67`；`SYLVA_TensorNetwork.lean:48`（空壳） |
| 文献依据 | 《Formalizing chemical physics using the Lean theorem prover》，DOI:10.1039/d3dd00077j（2024）；《Tensor networks for quantum computing》，Nature Reviews Physics，DOI:10.1038/s42254-025-00853-1（2025） |
| 与已有工作的差别 | 物理论文给证明，Lean 侧没有；仓库现有 `SYLVA_TensorNetwork.lean` 是 `True := trivial`，本条要求真定理 |
| 可证伪判据 | 观测量：Lean 编译结果与 `#print axioms`；阈值：0 `sorry`、0 本地 axiom、定理类型与论文一致；尺度：单定理 + 有限图 |
| 所需计算/实验 | 在 Lean+mathlib 中定义张量网络态与秩界，完成证明 |
| 被推翻会怎样 | 若必须引入“平坦谱/等距”等额外假设，U1 的适用范围收窄，IF2 工具档从 C 降为 D |

---

## B. 已被部分解决（标注文献与剩余缺口，不写成新猜想）

| 编号 | 条目 | 状态 | 文献依据 | 已做到哪一步 / 剩余缺口 | 锚点 |
|---|---|---|---|---|---|
| B1 | H3 全息=层间伴随；MERA=连接律几何 | **部分解决** | 《Holography of transmission lines: Insights of continuous MERA and AdS/CFT》，DOI:10.1142/s0217751x24501306（2024）；arXiv:2612.25466（2026） | MERA/cMERA 与 AdS 的离散对应已有大量工作；但“层间伴随对”这一 CNF 特有意涵没有定义，也没有证明。剩余缺口：把“伴随”写成函子并验证 | `framework/26_holographic_principle.md:17` |
| B2 | V1 O1–O10（十项开放问题） | **混合：部分解决 + 开放 + 定义不清** | 见下表 | 十项成熟度差异极大，不能打包；逐项见 B2 子表 | `papers/OPEN_PROBLEMS.md:16-25` |
| B3 | V2 张量网络字典 L2/L3 | **部分解决** | 《The JLMS formula in a large code with approximate error correction》，DOI:10.1007/jhep11(2026)197（2026）；《Large and small corrections to the JLMS Formula from replica wormholes》，DOI:10.1007/jhep08(2022)189（2022） | 一般张量网络/量子纠错码中的纠缠-几何字典已成熟；但 CNF 与索网上没有对应，L2/L3 仍缺 | `19_…md:12` |
| B4 | V3 cMERA 连续极限的三处伤口 | **部分解决** | 《Exact renormalization of wave functionals yields continuous MERA》，DOI:10.1103/physrevd.108.085004（2023）；arXiv:2612.25466（2026） | 高斯性与连续极限有进展；UV 完备性与逆向问题仍未统一解决。剩余缺口：给出误差界与逆问题稳定性 | `19_…md:12` |
| B5 | V4 黑洞熵对数修正作为可检验预言 | **部分解决（理论已做，观测未做）** | 《Revisiting the logarithmic corrections to the black hole entropy》，DOI:10.1007/jhep07(2025)058（2025）；《Novel logarithmic corrections to black hole entropy》，DOI:10.1088/1361-6382/ac95ef（2022） | 系数在不同理论中已大量计算；但没有判别性观测。剩余缺口：把系数差转成可测的观测阈值 | `framework/11_quantum_gravity.md:1336-1353` |
| B6 | V6 分形谱维数的形式化 | **部分解决** | 《Spectral properties of hyperbolic and fractal lattices》，DOI:10.52843/cassyni.c4tp0c（2026）；《Anderson Transition and Mobility Edges in a Family of 3D Fractal Lattices》，arXiv:2605.17953（2026） | 分形格点谱性质的物理/数值结果成熟；Lean 形式化为空。剩余缺口：形式化扩散方程与谱维数定义 | `SYLVA_FractalSpectralDimension.lean:33` |

### B2 子表：V1 的十项

| 子项 | 内容 | 状态 | 依据/说明 |
|---|---|---|---|
| O1 | α⁻¹ 的网络推导 | **开放，且缺同行评议共识** | 本轮检索只返回 Zenodo 非同行评议“拓扑推导”，不作为已解决证据；未见可复现的同行评议推导 |
| O2 | 非 BPS 黑洞熵 | **部分解决** | BPS/DT 计数有工作（《BPS black holes and Donaldson-Thomas invariants》，DOI:10.70675/67cbbd31z3235z4621zb111z9424ac，2026；《Modular anomaly of BPS black holes》，DOI:10.1007/jhep12(2024)180）；非 BPS 仍开放 |
| O3 | 暗能量全局谱 | **部分解决** | DESI 观测活跃（《Interpreting DESI's evidence for evolving dark energy》，DOI:10.1088/1475-7516/2024/12/007，2024）；网络谱预言未给 |
| O4 | 最小公理 DAG | **定义不清** | 查询遇 429，未取得文献；“最小”未定义（最小条数？最小依赖深度？） |
| O5 | NCG-TOE 映射 | **部分解决** | 《Spectral torsion of the internal noncommutative geometry of the Standard Model》，arXiv:2511.08159（2025）；谱三元组→SM 有大量工作，→TOE 未闭合 |
| O6 | p-adic Adelic | **部分解决** | 《General relativity from p-adic strings》，DOI:10.4310/atmp.2022.v26.n5.a4（2022）；p-adic→GR 有结果，→TOE 无 |
| O7 | Agda 形式化 | **部分解决** | 《A Formalization of the Generalized Quantum Stein's Lemma in Lean》，arXiv:2510.08672（2025）；《Normal Forms and Complete Relations for Circuits in Agda》，arXiv:2611.40581（2026） |
| O8 | 全库构建 | **开放（工程）** | 见 A3；无同行评议文献，属仓库工程 |
| O9 | 辛几何 | **定义不清** | 辛 GW 数学成熟（《Gromov–Witten theory and Noether–Lefschetz theory…》，DOI:10.1017/fms.2022.10，2022），但与 TOE 的映射未定义 |
| O10 | 费米子质量谱 | **开放，且缺同行评议共识** | 检索结果以 Zenodo 非同行评议“推导”为主，不作为证据 |

---

## C. 因定义不清无法成题

| 编号 | 条目 | 缺什么定义 | 锚点 |
|---|---|---|---|
| C1 | H1 七层架构覆盖全部 TOE 课题 | 缺“全部课题”的枚举与覆盖判据；缺“层”与物理能标/自由度之间的映射规则。现有文献只展示量子引力路线之争（《Quantum Gravity in 30 Questions》，DOI:10.22323/1.406.0316，2022），没有完备性定理 | `framework/TOE_MASTER_SYNTHESIS.md:23` |
| C2 | H5 常数由网络连通性涌现 | 缺“连通性→常数”的显式映射与标度起源；两旋钮一观测量无法定义预测。网络涌现文献（《Emergent stability in complex network dynamics》，DOI:10.1038/s41567-023-02020-8，2023；《Emergent scale-free networks》，DOI:10.1093/pnasnexus/pgae236，2024）不涉及基本常数 | `framework/09_other_constants_derivation.md` |
| C3 | H6 20 族/60 课题覆盖主要路线 | 缺“主要路线”的判定标准与遗漏检验；分类完备性不可证伪 | `framework/TOE_RESEARCH_ATLAS_2026.md:9,12` |
| C4 | H7 计数几何作为 TOE 数学基础 | 缺 GW/DT 不变量到物理观测量的映射；现有文献是纯数学（《Refined Gromov-Witten invariants》，arXiv:2410.00118，2024） | `papers/enumerative_geometry/paper_complete.pdf` 第 1 页 |
| C5 | V8 260 条 axiom（含千禧年） | 不是科学命题，是治理缺陷；“消除 axiom”的判据未定义（删掉？证明？降级？）。可参照《Where Formal Libraries Spend Their Axioms》，DOI:10.5281/zenodo.21769846（2026，非同行评议） | `sylva-compile-baseline/README.md:34` |

---

## D. 汇总表

| 类别 | 条数 | 条目 |
|---|---:|---|
| 开放、已落成可证伪猜想 | **7** | A1=E10 编译；A2=E8 axiom 污染；A3=E6 全库构建；A4=V5 对数振幅；A5=H4 因果锥；A6=H2 层间 RG；A7=V7 张量网络形式化 |
| 已被部分解决 | **6** | H3、V1（十项混合）、V2、V3、V4、V6 |
| 已被完全解决 | **0** | — |
| 因定义不清无法成题 | **5** | H1、H5、H6、H7、V8 |
| 合计 | **18** | H1–H7（7）+ V1–V8（8）+ E6/E8/E10（3） |

**一句话**：真正能马上做的是 A1–A3（编译与公理追踪，成本以天计）；A4–A7 需要先补定义或写代码；B 类六条不宜再包装成“新猜想”；C 类五条在补上定义之前，写成猜想只会制造不可证伪的文本。

---

## 附录：文献核验记录

- 检索接口：OpenAlex `works?search=…&filter=from_publication_date:2022-01-01`；arXiv `export.arxiv.org/api/query`。
- 每条 DOI/arXiv 均来自本轮返回结果，未手工编造；未返回作者字段的条目只写标题、年份、DOI。
- H3、O4 查询遇 HTTP 429，已在对应条目标注“检索受限”，未用其他条目替代。
- Zenodo 条目统一标注“非同行评议”，不作为“已解决”依据。
