# 重整化群与柔性索网 / 分形格点：机制甄别报告

> 目的：不是写一篇 RG 综述，而是回答一个可操作的判断问题——**RG 的哪些机制能真正搬到柔性索网 / 分形格点结构上，哪些只是借词。**
> 判定标准：物理对应（可测的控制参数、发散的长度尺度、可检验的标度关系），**不接受概念类比**。
> 核验日期：2026-12-20。核验方式：arXiv API + OpenAlex API 逐条比对标题 / 作者 / 刊名 / 卷页 / DOI；卷页以 API 返回为准，不凭记忆。
> 标注规则：`✔` 已核验；`≈` 仅预印本或期刊版本未能核验；`✗` 未能核验（不得作为引用依据）。

---

## 0. 结论先行

1. **“秩计数属于 RG”这个说法不成立。** `rank = 2N−2L`（方格，L=8 → 112）与 `rank = 2N−2`（三角格，L=8 → 126）是**约束计数 / 线性代数**的结果，不含粗粒化、不含重标度、不含不动点、不含可调控制参数。RG 的判定门槛是“存在发散的关联长度 ξ 与标度变换”，而这两个数在固定几何下**对任何 L 都成立**，没有临界点可趋近。属 **D 档**。
2. **方格的 2L 个零模有精确的物理身份**：中心力方格在 z=4 时“每行每列各有一个零模”（Mao–Xu–Lubensky 2010；Ellenbroek–Mao 2011），L 行 + L 列 = 2L，与 2N−2L 的零空间维数逐一对应。这是**边界/几何简并**（亚广延，~L^{d−1}），不是临界涨落。它的正确解释框架是 **Maxwell 格点 / 等静定理论**（含拓扑保护边界模，Kane–Lubensky 2014），不是 RG。
3. **真正可搬的 A 档机制只有四条**：(a) 真实空间抽取（decimation）RG 用于**分层 / 分形**弹簧网络；(b) 上层临界维度附近的 RG 流（**并且 d_u = 2**，正好是索网的维度，意味着对数修正而非干净幂律）；(c) 有限尺寸标定 + 标度坍缩作为**证伪判据**（附定量质量指标）；(d) 单参数控制下的临界标度（p_c, ν, β, D_f, z）与 hyperscaling 自洽性检验。
4. **刚性渗流是一个真临界现象，但“RG 真被用过”只发生在分层格点上。** 二维通用刚性渗流的最佳数值：`p_c = 0.6602741(4)`，`ν = 1.1694(8)`，`D_f = 1.8423(7)`（Javerzat–Notarmuzi, PRX 2026）。理论侧是 CFT/SLE（κ≈2.9）与分层格点上的精确 RG，**不是**对真实二维格点的实空间 RG。仓库现有 `ν≈1.21±0.06` 是旧值，应更新。
5. **“分形 ⇒ 可用分形 RG”是 C/D 档借词。** 反证有二：同一分形维数 `d_f = log3/log2` 的等静定弹簧网络会出现**两组不同的粘弹指数**（Karakoulaki–Head 2022）；弹性指数本身**非普适**（Head–MacKintosh–Levine 2003）。分形维数不是 RG 的通行证，连通性 + 等静定性才是。
6. **RG × 储备池：目前没有实证工作，只有“临界性 × 性能”的实证工作。** “edge of chaos 最优”已被明确反驳（Carroll, Chaos 2020）。深度网络 × RG 属 **C 档且仍在争论**（Mehta–Schwab 仅预印本；Lin–Tegmark 的反例；Schwab–Mehta 的回应）。

---

## 1. 分档定义（先说清楚尺子）

| 档 | 含义 | 判据 |
|---|---|---|
| **A** | 有直接物理对应，且方法可直接搬 | 存在可测控制参数 + 发散长度尺度 + 已发表的标度关系；方法（变换 / 判据 / 指数关系）可原样套到索网上 |
| **B** | 有物理对应，但需改造 | 物理机制对得上，但文献里的具体结论依赖其模型细节（如热涨落、弯曲刚度、平均场），搬到索网必须重新推导或重新标定 |
| **C** | 只是数学类比 | 共享数学结构（自相似、粗粒化、固定点），但没有共享的物理量与可测预言；不能据此做实验设计 |
| **D** | 不成立或已被反驳 | 与已知结果矛盾，或把计数 / 记号误当机制 |

补充：本报告把“**临界现象真的存在**”与“**RG 真的被用作工具**”分开打分。前者为真不蕴含后者——这是本项目最容易含混的地方。

---

## 2. 方向一：Wilson 型 RG 的基本结构（什么是必须满足的）

Wilson 的三件套不是修辞，是**可操作的条件**：

1. **粗粒化（coarse-graining）**：对短程自由度积分掉，得到同一形式但参数被改写的有效哈密顿量。关键要求是**存在一个尺度分离**：微观截断 a ≪ 关联长度 ξ。
2. **重标度（rescaling）**：把长度单位除以因子 b，使有效理论回到与原理论同一函数空间；参数随之流动，形成流线。
3. **不动点与算子分类**：在不动点处线性化，得到标度算子；相关算子（relevant）增长、无关算子（irrelevant）衰减、边缘算子（marginal）需二阶分析。**普适性 = 无关算子被冲刷掉**，于是微观细节不影响临界指数。

**“有效理论成立”的条件**（这是本项目最该拿去自查的一条）：
- 必须能写出一个**只含少数相关算子**的有效作用量，且截断误差（无关算子）随 b 增长而衰减；
- 必须存在**发散的 ξ**，否则没有尺度分离，粗粒化不改变物理（流的“不动点”是平庸的）；
- 边缘算子（在弹性问题里通常是**维度 d = d_u** 或**等静定点 z = 2d**）会导致对数修正，此时幂律拟合并不能证明 RG。

主要文献（均已核验）：

- Wilson, *Renormalization Group and Critical Phenomena. I.*, Phys. Rev. B **4**, 3174 (1971) ✔
- Wilson, *… II. Phase-Space Cell Analysis of Critical Behavior*, Phys. Rev. B **4**, 3184 (1971) ✔
- Wilson & Kogut, *The renormalization group and the ε expansion*, Phys. Rep. **12**, 75 (1974) ✔
- Wilson, *The renormalization group and critical phenomena*（诺贝尔演讲）, Rev. Mod. Phys. **55**, 583 (1983) ✔
- Goldenfeld, *Lectures on Phase Transitions and the Renormalization Group*, CRC Press（1992 初版 / 2018 重印, doi:10.1201/9780429493492）✔
- Cardy, *Scaling and Renormalization in Statistical Physics*, Cambridge Univ. Press (1996, doi:10.1017/cbo9781316036440) ✔

> **对索网的直接含义**：在固定几何（z=4 或 z=6 的规则格点）下，**不存在**任何需要被积分掉的尺度分离——没有热涨落、没有无序平均、没有 ξ。此时“粗粒化”只能是**几何重采样**（把 2×2 单元缩成一个超节点），而重采样后的网络**不再是同一族**（配位数、边界条件、单边约束全部改变）。这正是“借词”与“机制”的分界线：**RG 要求粗粒化后落在同一族里**。

---

## 3. 方向二：格点抽稀 / 分块 RG 在弹性与弹簧网络上的真实应用

### 3.1 Migdal–Kadanoff 与 decimation：原本是给自旋系统的

- Kadanoff, *Notes on Migdal's recursion formulas*, Ann. Phys. **100**, 359 (1976, doi:10.1016/0003-4916(76)90066-x) ✔
- Migdal 1975 年俄文原刊（ZhETF **69**, 1457）无 DOI，**未能通过 API 核验**；可核验的等价来源是上条 Kadanoff。
- MK 的实质：**先键移（bond moving）再一维抽取**，把 d 维问题降成一维递推。它给出的是近似不动点，精度在低维差。

**结论**：MK 本身不能直接搬。索网不是自旋系统，键移会破坏力学平衡（把刚度在空间上重新分配等于改边界条件）。**但“分块 + 抽取 + 检查是否回到同一族”这个思路可以搬**——这是 A 档方法，见 3.3。

### 3.2 分层格点上的精确 RG（真正跑通的机制）

- **Stinchcombe & Thorpe**, *Renormalization group treatment of rigidity percolation*, arXiv:1107.4982 (2011) ≈（期刊版信息未核实；arXiv 列表页标注 J. Phys. (NY) **327**, 959 (2012)，我无法核验该刊名，故按预印本引用）
  - 内容：在**分层格点**上对刚性渗流做精确 RG，得到二阶转变、不稳定不动点；`β = 0.0775`，`dν = 3.533`；并论证**软模数 F 扮演自由能角色**，从而得到 α 并验证 hyperscaling。
  - 为什么重要：这是“把 RG 真正用在**刚性**（而非连通性）上的少数工作之一”，并且给出了“软模数 = 自由能”的对应——这一条对索网最有用，因为索网的序参量天然就是**零模数 / 秩亏**。
  - **但**：分层格点的 β=0.0775 与二维通用刚性渗流的 β≈0.18 不是一个数，说明分层格点 RG **不是**二维普适类的可靠近似。搬用时只能搬**方法**，不能搬**指数**。
- **Barré**, *Hierarchical models of rigidity percolation*, Phys. Rev. E **80**, 061108 (2009, doi:10.1103/PhysRevE.80.061108) ✔
- **Barré**, *Combinatorial Models of Rigidity and Renormalization*, J. Stat. Phys. **146**, 359 (2011, doi:10.1007/s10955-011-0394-5) ✔
  - 内容：把刚性表述成组合（图论）问题，在分层图上构造可解的 RG。这是“组合 RG”，对索网可搬性较好（因为 pebble game 本身就是组合的）。
- **Monthus & Garel**, *Random elastic networks: strong disorder renormalization approach*, J. Phys. A **44**, 085001 (2011, doi:10.1088/1751-8113/44/8/085001) ✔
  - 内容：对随机质量–随机弹簧网络定义**强无序实空间 RG**：反复消去频率最高的局域振动模（质量或弹簧），并给出 RG 规则的精度论证。
  - 这是**真正意义上的 decimation 作用在弹簧网络上**：消去一个模 = 重正化其邻居的等效刚度。
  - 搬用价值：可直接用于“索网模态谱的低频端由谁控制”的问题；但它处理的是**无序局域化**，不是临界弹性。属 A 档方法、B 档目标。

### 3.3 有热涨落 / 弯曲刚度的弹簧网络：实空间 RG 的现代版本

- **Arzash, Gannavarapu & MacKintosh**, *Mechanical criticality of fiber networks at a finite temperature*, Phys. Rev. E **108**, 054403 (2023, doi:10.1103/PhysRevE.108.054403) ✔
  - 内容：z 低于 Maxwell 阈值的弹簧网络在剪切下从柔性到刚性的**力学相变**；作者建立**基于实空间重整化的标度理论**，给出各指数间关系，并用 Monte Carlo 验证，还识别出熵弹性 `G ∝ T^α`（亚线性）。
  - 这是“实空间 RG + 力学临界 + 数值验证”的**当前最佳范本**，而且对象是**半柔性纤维网络**（与索网最接近的连续介质类）。
  - 搬用注意：其临界性由**有限温度熵效应**驱动；零温索网没有熵，因此必须换成“预张力 / 斜撑概率”作为控制参数，指数会变。

### 3.4 小结（方向二）

| 机制 | 档 | 理由 |
|---|---|---|
| 分层 / 分形格点上的精确 RG | **A** | 有真实不动点与指数；软模数=自由能；但指数不可移植 |
| 组合（pebble-game 型）RG | **A** | 与索网的约束计数天然同构 |
| 强无序实空间 RG（模式消去） | **A** | 直接作用在弹簧网络上，规则明确 |
| 有限温暖和弹簧网络的实空间 RG | **A**（需改造） | 范本完整，但控制参数与熵机制要换 |
| Migdal–Kadanoff 键移 | **C** | 键移破坏力学平衡，索网上不成立 |

---

## 4. 方向三：刚性渗流 / jamming / 等静定性——有没有发散长度尺度？RG 真用过吗？

### 4.1 有发散长度尺度，是真的临界现象

- **Javerzat & Notarmuzi**, *Fast Algorithm for 2D Rigidity Percolation*, Phys. Rev. X **16**, 031032 (2026, doi:10.1103/sv88-j2wj)；预印本 arXiv:2507.00741 ✔
  - 精确值：`p_c = 0.6602741(4)`，`ν = 1.1694(8)`，`D_f = 1.8423(7)`（>5 亿节点）。
  - **这是仓库里 `p_c≈0.6602, ν≈1.21, β≈0.18` 的权威更新源**：p_c 对上，ν 应更新为 1.1694(8)。
- **Javerzat & Bouzid**, *Evidences of conformal invariance in 2d rigidity percolation*, Phys. Rev. Lett. **130**, 268201 (2023)；arXiv:2210.06271 ✔
  - 刚性团簇在临界点**共形不变**；用 CFT 预言普适有限尺寸效应。
- **Javerzat**, *Schramm–Loewner evolution in 2d rigidity percolation*, Phys. Rev. Lett. **132**, 018201 (2024)；arXiv:2301.07614 ✔
  - 界面由 SLE_κ 描述，`κ ≈ 2.9`；与 D_f、ν 通过 CFT 关系自洽。
- **Moukarzel & Duxbury**, *Comparison of rigidity and connectivity percolation in two dimensions*, Phys. Rev. E **59**, 2614 (1999)；arXiv:cond-mat/9702249 ✔
  - `ν_gr = 1.16 ± 0.03`（与上面的 1.1694 一致），`β'_gr = 0.25 ± 0.02`（backbone 指数）；连通性 `ν_c = 4/3`（精确）。
  - **重要负结果**：把方格加斜撑得到的“generic braced square net”族出现**一阶**刚性转变（backbone 密度在 p_c 处跳变），而通用刚性类是二阶。→ 方格附近的相变性质对微观构造极端敏感。
- **Ellenbroek & Mao**, *Rigidity percolation on the square lattice*, EPL **96**, 54002 (2011, doi:10.1209/0295-5075/96/54002) ✔
  - 方格中心力 z=4 **是等静的，但只有亚广延数目的软模**；通过随机加次近邻键使其刚化；作者把它映射成双色随机图的连通性问题，**导出精确递推方程**，在无穷体积极限下求得：等静点处是**混合一阶–二阶**转变。
  - 这条对本项目最要害：**方格在等静点不是干净的二级临界点**，不存在“方格 RG 不动点”可谈。
- **Mao, Xu & Lubensky**, *Soft modes and elasticity of nearly isostatic lattices: randomness and dissipation*, Phys. Rev. Lett. **104**, 085504 (2010)；arXiv:0909.2616 ✔
  - 原文措辞：方格“has a zero mode for each row and column, and it does not support shear”。
  - 用 CPA（相干势近似，即动力学平均场）给出 `κ_m ~ P²`（P = 次近邻键比例）、`ω* ~ P`，以及**发散长度 `l* ~ P^{−1}`**，并写出标度形式 `κ̃_m(ω) = κ_m h(ω/ω*)`。
  - **这就是本项目要找的“发散长度尺度 + 标度函数 + 坍缩对象”**，而且控制参数明确（斜撑比例 P）。注意：这是**平均场级**结果，ν=1 是平庸值，不是非平庸不动点。
- **Lubensky, Kane, Mao, Souslov & Sun**, *Phonons and elasticity in critically coordinated lattices*, Rep. Prog. Phys. **78**, 073901 (2015) ✔（有 corrigendum: **78**, 109501）
  - 临界配位（z=2d）格点的系统综述：软模、非仿射弹性、边界模、拓扑分类。**这是本项目“亚广延软模”的正确理论归属。**
- **Kane & Lubensky**, *Topological boundary modes in isostatic lattices*, Nature Physics **10**, 39 (2014, doi:10.1038/nphys2835) ✔
  - 等静定格点的软模可以是**拓扑保护**的边界模，由体拓扑不变量决定，**不需要临界性**。
  - 对项目的意义：2L 个零模更可能是**拓扑/几何保护**，而非临界涨落。用“拓扑”解释比用“RG”解释更贴证据。
- **Tighe**, *Floppiness, cutting, and freezing: Dynamic critical scaling near isostaticity*, Phys. Rev. Lett. **109**, 168303 (2012)；arXiv:1203.3411 ✔
  - 等静点附近存在**动力学标度**（含临界慢化型谱），并给出有限尺寸标定。
- **O'Hern, Silbert, Liu & Nagel**, *Jamming at zero temperature and zero applied stress*, Phys. Rev. E **68**, 011306 (2003) ✔；**Liu & Nagel**, *Jamming is not just cool any more*, Nature **396**, 21 (1998, doi:10.1038/23819) ✔
- **Parisi & Zamponi**, *Mean-field theory of hard sphere glasses and jamming*, Rev. Mod. Phys. **82**, 789 (2010) ✔
  - 平均场完整理论（fullRSB 不动点）。**注意：这是“平均场固定点”，不是“实空间 RG”**——常被混为一谈。

### 4.2 RG 是否真被用过：分三种情况

1. **分层 / 分形格点上：是。** Stinchcombe–Thorpe；Barré。得到真不动点与指数，但与二维普适类不对应。
2. **上层临界维度附近：是（2025 年刚出现）。**
   - **Thornton, Liarte, Cohen & Sethna**, *Universal scaling solution for a rigidity transition: Renormalization group flows near the upper critical dimension*, Phys. Rev. E **111**, 045508 (2025)；arXiv:2407.14586 ✔
   - 结论要点：CPA（动力学平均场）在 **d = 2** 出现**对数修正**；把理论解到任意维后证明这是**上层临界维度 `d_u = 2`** 的症状；用正规形理论把它解释成 RG 流上的**跨临界分岔**，并给出普适非线性系数；驱动分岔的是一个在 d>2 **危险无关**（dangerously irrelevant）的变量，它承载长波声子与低频弹性耗散。
   - **对本项目极关键**：二维索网正好坐在 `d_u = 2` 上。这意味着**即使**调到临界点，看到的也应是**带对数修正的标度**，不是干净幂律。谁拿一条纯幂律拟合二维索网并宣称“拿到了 ν”，谁就在撒谎。
3. **真实二维格点上：没有可靠的实空间 RG。** 二维刚性渗流的指数目前由大规模数值 + CFT/SLE 决定，RG 只提供“为什么普适”的语言。

### 4.3 小结（方向三）

| 主张 | 档 | 依据 |
|---|---|---|
| 刚性渗流存在发散 ξ 与临界指数 | **A** | PRX 2026 精确值；CFT/SLE 自洽 |
| 分层格点上 RG 可用于刚性 | **A** | Stinchcombe–Thorpe；Barré |
| 上层临界维度附近的 RG 流（d_u=2） | **A** | Thornton et al. PRE 2025 |
| 二维刚性渗流已有可信的实空间 RG 指数 | **D** | 无此类结果；指数来自数值 + CFT |
| 方格 z=4 可作为干净临界宿主 | **D** | Ellenbroek–Mao：亚广延软模 + 混合一阶/二阶 |
| 平均场 fullRSB 不动点 = 实空间 RG | **C** | 概念混用 |

---

## 5. 方向四：分形格点的力学、反常弹性、分形上的 RG

### 5.1 经典图景：fracton 与反常振动谱

- **Alexander & Orbach**, *Density of states on fractals: « fractons »*, J. Physique Lett. **43**, L625 (1982, doi:10.1051/jphyslet:019820043017062500) ✔
  - 分形上的振动谱不是 Debye 型；引入 fracton 与谱维数。**这是“反常弹性/反常动力学”的源头概念。**
- **Nakayama, Yakubo & Orbach**, *Dynamical properties of fractal networks: Scaling, numerical simulations, and physical realizations*, Rev. Mod. Phys. **66**, 381 (1994, doi:10.1103/RevModPhys.66.381) ✔
  - 权威综述：分形网络的标度、局域化（superlocalization）、数值与实验实现。**要谈“分形上的 RG”，这是唯一必需的入口文献。**
- **Kantor & Webman**, *Elastic Properties of Random Percolating Systems*, Phys. Rev. Lett. **52**, 1891 (1984, doi:10.1103/PhysRevLett.52.1891) ✔
  - 渗流簇上的弹性指数问题（弹性与连通性不同普适类）。

### 5.2 等静定 + 分形：目前最接近“索网 + RG”的真工作

- **Head**, *Viscoelastic scaling regimes for marginally-rigid fractal spring networks*, Phys. Rev. Lett. **129**, 018001 (2022)；arXiv:2201.05391 ✔
  - 构造一族**边缘刚性（等静定）分形弹簧网络**（分形结构可延伸到可控长度），算 `G*(ω)`：
    - 低频：`G′ ≈ G″ ∝ ω^Δ`，`Δ = 1/2`；
    - 中频（分形区间）：`G′ ∝ G″ ∝ ω^{Δ′}`，理论预言 `Δ′ = (ln3 − ln2)/(ln3 + ln2) ≈ 0.369`；
    - 交叉频率随分形尺寸增大而下移，呈扩散型色散。
  - **为什么这是 A 档**：等静定 + 分形 + **由生成规则直接算出的指数**（对数比形式），这正是“RG 味道”的正确用法（逐代递推而非拟合）。而且它对索网有直接对应：边缘刚性网络的低频标度。
- **Karakoulaki & Head**, *Distinct viscoelastic scaling for isostatic spring networks of the same fractal dimension*, arXiv:2208.02026 (2022) ≈（期刊版未核实）
  - 把 Sierpinski 三角的生成规则推广成 4 个**同维数** `d_f = log3/log2` 的分形；四者都是等静的，但只出现**两组不同的粘弹指数**。
  - 结论原文：即使连通性固定，`power-law viscoelasticity cannot generally be a function of the fractal dimension alone`。
  - **这是“分形维数 ⇒ RG 可用”的直接反例**，应写进任何想用 d_f 论证 RG 的稿子里当作自我否证。

### 5.3 同维数 ≠ 同普适类：弹性指数非普适

- **Head, MacKintosh & Levine**, *Non-universality of elastic exponents in random bond-bending networks*, Phys. Rev. E **68**, 025101(R) (2003, doi:10.1103/PhysRevE.68.025101) ✔
  - 加弯曲刚度后，弹性指数**不是普适的**，随微观模型改变。
  - 对索网：单边（只受拉）约束 + 弯曲刚度 + 阻尼都会改变弹性指数。所以**任何指数都必须在本体系上重新测**，不能从文献搬。
- **Liu, Henkes & Schwarz**, *Frictional rigidity percolation and minimal rigidity proliferation*, Phys. Rev. X **9**, 021006 (2019, doi:10.1103/PhysRevX.9.021006) ✔
  - 明确指出：pebble-game 得到的（组合）指数与格点是否 regular/generic 无关，**但弹性指数（来自动力学矩阵）不是**。
  - **这一句正是本项目的方法论分界线**：若你测的是**秩 / 零模数**，你拿到的是组合量（较普适）；若你测的是**刚度 / 模量**，你拿到的是弹性量（非普适，必须自己标定）。

### 5.4 小结（方向四）

| 机制 | 档 | 说明 |
|---|---|---|
| 等静定分形网络的逐代递推 + 对数比指数 | **A** | Head PRL 2022；可直接照做 |
| fracton / 谱维数 / superlocalization 的标度框架 | **A**（诊断用） | 用于判断“是否处在分形标度区” |
| 弹性渗流指数 | **B** | 依赖弯曲刚度等细节，须自测 |
| “d_f 相同 ⇒ 可共用 RG / 指数” | **D** | Karakoulaki–Head 反例 |
| “分形边界 + 规则格点混用 d_f 论证 RG” | **D** | 见 §9 对仓库 `d_f = 1.4148` 的说明 |

---

## 6. 方向五：RG × 储备池 / 临界性 / edge of chaos

### 6.1 “临界性 ⇒ 计算能力”：有实证，但在神经储备池上

- **Bertschinger & Natschläger**, *Real-Time Computation at the Edge of Chaos in Recurrent Neural Networks*, Neural Computation **16**, 1413 (2004, doi:10.1162/089976604323057443) ✔
- **Legenstein & Maass**, *Edge of chaos and prediction of computational performance for neural circuit models*, Neural Networks **20**, 323 (2007, doi:10.1016/j.neunet.2007.04.017) ✔
- **Boedecker, Obst, Lizier, Mayer & Asada**, *Information processing in echo state networks at the edge of chaos*, Theory in Biosciences **131**, 205 (2012, doi:10.1007/s12064-011-0146-8) ✔（**注意刊名**：常被误引成 Cognitive Computation）- **Dambre, Verstraeten, Schrauwen & Massar**, *Information Processing Capacity of Dynamical Systems*, Scientific Reports **2**, 514 (2012, doi:10.1038/srep00514) ✔
  - 给出**信息处理容量（IPC）**的完备正交分解：把“记忆容量”拆成各阶非线性记忆的容量谱，并证明总容量受系统自由度上限约束。
  - **这是本项目“记忆容量”唯一应该用的可证伪度量**：单一 MC（memory capacity）标量无法区分“记忆”与“非线性”，IPC 谱可以。

### 6.2 “edge of chaos 最优”：已被反驳

- **Carroll**, *Do Reservoir Computers Work Best at the Edge of Chaos?*, Chaos **30**, 121109 (2020, doi:10.1063/5.0038163)；arXiv:2012.01409 ✔
  - 给出两个反例：容量在**接近**稳定边缘时反而下降（广义同步破坏 / 任务不匹配）。原文结论：`The edge of stability as an optimal operating point ... is not in general true`。
- **Carroll**, *Mutual Information and the Edge of Chaos in Reservoir Computers*, arXiv:1906.03186 (2019) ≈

### 6.3 RG 与储备池：有无实证？

- 检索结果：**没有**把 RG 作为工具用在储备池动力学上的实证工作（arXiv 全库检索 `"reservoir computing" + renormalization` 无相关命中；仅有下面两条“普适性/临界性”工作）。
- **Haruna, Toshio & Nakano**, *Path integral approach to universal dynamics of reservoir computers*, arXiv:2112.01886 (2021) ≈
  - 用路径积分在热力学极限下证明随机储备池的**普适类只依赖耦合常数二阶累积生成函数的渐近行为**，并给出相图（同步、混沌、任务性能）；发现**相变附近性能显著提升**（包括非混沌边界附近）。
  - 这是“储备池的普适性分类”，**接近 RG 的语言（普适类、热力学极限、累积量），但没有粗粒化与不动点**。判 **B/C**：提供了“为什么微观细节不重要”的机制，但没有可搬到索网的 RG 变换。
- **Morales, Di Santo & Muñoz**, *Unveiling the intrinsic dynamics of biological and artificial neural networks: from criticality to optimal representations*, arXiv:2307.10669 (2023) ≈
  - 对千级神经元记录做**唯象 RG（phenomenological RG）分析**，并显示用储备池范式训练的网络在性能最优时内部状态**趋于近临界**。
  - 这是目前“RG 语言 + 储备池”最接近实证的一篇，但对象是**神经数据与神经储备池**，不是机械网络；且“唯象 RG”是数据驱动的粗粒化拟合，不是从微观模型推出的变换。判 **B**（机制可信）/**C**（对索网不可直接搬）。

### 6.4 小结（方向五）

| 主张 | 档 |
|---|---|
| 临界性 / 稳定边缘与储备池性能相关（神经储备池，实证） | **B** |
| IPC 谱是记忆容量的正确可证伪度量 | **A**（度量层面） |
| “edge of chaos 必然最优” | **D**（Carroll 2020 反驳） |
| RG 已被用于储备池的机制分析 | **C**（只有“普适类/临界性”语言，无 RG 变换） |
| “索网在临界点 ⇒ 记忆容量最优 ⇒ 这是 RG” | **C**（三段论每一段都缺证据） |

---

## 7. 方向六：标度坍缩与有限尺寸标定——作为可证伪判据的具体做法

这一节是全篇最可直接执行的部分。**它是 A 档**：与具体物理无关，只要求“存在临界点”。

### 7.1 基础理论

- **Fisher & Barber**, *Scaling Theory for Finite-Size Effects in the Critical Region*, Phys. Rev. Lett. **28**, 1516 (1972, doi:10.1103/PhysRevLett.28.1516) ✔
  - 有限尺寸标定 ansatz 的原始文献：`A(L, t) = L^{ω/ν} 𝓕(t L^{1/ν})`。

### 7.2 坍缩质量的定量指标（不要用“看起来很好”）

- **Bhattacharjee & Seno**, *A Measure of data-collapse for scaling*, J. Phys. A **34**, 6375 (2001, doi:10.1088/0305-4470/34/33/302)；arXiv:cond-mat/0102515 ✔
  - 给出“坍缩质量” S 的定义：把不同 L 的曲线按候选指数搬到标度变量上，用相邻点间的插值残差求和；**S 最小时给出最优指数与置信区间**。
  - **这是把“坍缩图”从看图变成拟合的标准化做法**，也是拒稿/自证的硬依据。

### 7.3 力学网络上的实例（可照抄的写法）

- **Goodrich, Liu & Sethna**, *Scaling theory for the jamming transition*, arXiv:1510.03469 (2015) ≈
  - 三场标度 ansatz：`E(Δφ, ε, 1/N)`，即压缩应变、剪切应变、**逆系统尺寸**三者一起进标度函数；并明确写出“成功的 ansatz 意味着存在涌现标度不变性，因此**应该可以**建立 jamming 的 RG 理论”。
  - 注意其诚实措辞：**“应该可以”**，不是“已经”。
- **Arzash et al.**, PRE **108**, 054403 (2023) ✔ —— 实空间 RG 标度关系 + MC 验证的完整范例。
- **Tighe**, PRL **109**, 168303 (2012) ✔ —— 动力学标度（含弛豫时间）。

### 7.4 可执行协议（建议直接写进 M1 验收）

1. **选序参量**：`P_rigid(p, L)`（最大刚性团簇占比，pebble game 精确判定）或 `G(p, L)`（剪切模量）。
2. **定控制参数**：键稀释 p、斜撑比例 P、或预张力比 `T/T_c`。**必须是单一、可单调扫描、可重复设定的量。**
3. **扫尺寸**：`L ∈ {8, 12, 16, 24, 32, 48, 64}`，每个 L 至少 5 个控制参数点落在“疑似临界窗口”内，每点 ≥ 200 次独立实现（无序平均）。
4. **做坍缩**：以 `L^{β/ν} P_rigid` 对 `(p − p_c) L^{1/ν}` 作图；用 Bhattacharjee–Seno 的 S 指标做二维最小化，输出 `(p_c, β/ν, 1/ν)` 与 1σ 误差。
5. **验收阈值（可预先登记，避免事后拟合）**：
   - 参与坍缩的数据跨越 **≥ 1.5 个十倍程**的标度变量；
   - 至少 **4 个不同 L** 进入同一坍缩；
   - 指数在**剔除任一 L** 后漂移 < 2σ；
   - **负对照**：用同一管线处理**已知无干净标度的体系**（如完美方格 z=4，见 Ellenbroek–Mao），若它也“坍缩得很好”，说明管线有假阳性。
6. **无关算子检验（这一步决定“是不是 RG”）**：在保持控制参数不变的前提下，改动微观细节——加弯曲刚度 `κ_b`、加阻尼、改单边约束阈值——若指数**不变**，才有普适性可谈；若变（Head et al. 2003 的警告），则只能得到**本体系专属**的标定曲线，不能叫普适类。
7. **对数修正检查（二维必做）**：由于 `d_u = 2`（Thornton et al. 2025），把 `P_rigid` 对 `(p−p_c)(ln L)^{...}` 或 `(p−p_c) L^{1/ν} / ln L` 也做一次坍缩，比较两种 ansatz 的 S 值。**若对数 ansatz 明显更好，就不要报纯幂律指数。**

---

## 8. 方向七：深度学习 × RG 属于哪一档

- **Mehta & Schwab**, *An exact mapping between the Variational Renormalization Group and Deep Learning*, arXiv:1410.3831 (2014) ≈
  - 在受限玻尔兹曼机（RBM）与变分 RG 之间建立精确对应（Kadanoff 型分块 + 变分自由能）。
  - **核验结果：OpenAlex 中仅有 arXiv 记录，未见期刊版本（截至 2026-12），被引约 481。** 引用时须写“预印本”。
- **Lin, Tegmark & Rolnick**, *Why does deep and cheap learning work so well?*, J. Stat. Phys. **168**, 1223 (2017, doi:10.1007/s10955-017-1836-5)；arXiv:1608.08225 ✔
  - 提出该映射“不成立”的反例。
- **Schwab & Mehta**, *Comment on “Why does deep and cheap learning work so well?”*, arXiv:1609.03541 (2016) ≈
  - 反驳上述反例，指其误解了 Kadanoff 变分 RG。
  - **要点：这条类比至今仍在争论中，且争论点是数学细节而非实验。**
- **Koch-Janusz & Ringel**, *Mutual Information, Neural Networks and the Renormalization Group*, Nature Physics **14**, 578 (2018, doi:10.1038/s41567-018-0081-4)；arXiv:1704.06279 ✔
  - 这是**真的 RG 构造**（用互信息找最优粗粒化变量），但目标是“从数据里学出 RG 变换”，不是“用 RG 解释一个力学系统”。

**分档**：
- 深度学习 × RG 的**精确映射**：**C**（数学对应，限于特定架构 RBM/变分 ansatz；无物理量共享；且被质疑）。
- 用神经网络**实现** RG 粗粒化（Koch-Janusz–Ringel）：**B**（方法真实可用，但与本项目无关）。
- “索网是物理神经网络，因此索网属于 RG”：**D**（双重借词：既借“神经网络”，又借“RG”）。

---

## 9. 分档总表

| # | 机制 / 主张 | 档 | 关键文献 | 对索网可用性 |
|---|---|---|---|---|
| 1 | 分层/分形格点上的精确 RG（软模数=自由能） | **A** | Stinchcombe–Thorpe 2011；Barré 2011 | 可搬方法，不可搬指数 |
| 2 | 组合（pebble-game）RG | **A** | Barré 2009/2011 | 与秩/零模计数同构，最易落地 |
| 3 | 强无序实空间 RG（消去最高频模） | **A** | Monthus–Garel 2011 | 直接作用于弹簧刚度 |
| 4 | d_u=2 附近的 RG 流 + 对数修正 | **A** | Thornton et al. 2025 | **二维索网必做** |
| 5 | 有限尺寸标定 + 定量坍缩指标 | **A** | Fisher–Barber 1972；Bhattacharjee–Seno 2001 | 立刻可做 |
| 6 | 力学临界的三场标度 ansatz（含 1/N） | **A** | Goodrich–Liu–Sethna 2015 ≈ | 立刻可做 |
| 7 | 等静定分形网络的逐代递推指数 | **A** | Head PRL 2022 | 分形索网的模板 |
| 8 | IPC 谱（记忆容量度量） | **A** | Dambre et al. 2012 | 替换单一 MC |
| 9 | 刚性渗流临界标度（p_c, ν, D_f） | **B** | PRX 2026；PRL 2023/2024 | 物理真实，但 RG 非工具 |
| 10 | CPA / 动力学平均场：`l*~P^{-1}`、`κ~P²` | **B** | Mao–Xu–Lubensky 2010 | 给出可测发散长度 |
| 11 | 弹性渗流指数 | **B** | Kantor–Webman 1984 | 须在本体系重测 |
| 12 | 拓扑边界模解释亚广延软模 | **B**（替代解释） | Kane–Lubensky 2014 | 比 RG 更贴证据 |
| 13 | fracton / 谱维数 / 反常动力学 | **B**（诊断） | Alexander–Orbach 1982；RMP 1994 | 判断是否进入分形标度区 |
| 14 | 临界性 ↔ 储备池性能 | **B** | Legenstein–Maass 2007；Boedecker 2012 | 需自行复现 |
| 15 | 储备池的普适类（路径积分） | **B/C** | Haruna et al. 2021 ≈ | 无 RG 变换 |
| 16 | 深度学习 × RG 精确映射 | **C** | Mehta–Schwab 2014 ≈；Lin et al. 2017；Schwab–Mehta 2016 | 无关 |
| 17 | Migdal–Kadanoff 键移 | **C** | Kadanoff 1976 | 破坏平衡，不可用 |
| 18 | “秩计数 = RG” | **D** | — | 计数非变换 |
| 19 | “d_f 相同 ⇒ 同一 RG / 指数” | **D** | Karakoulaki–Head 2022 ≈ | 已被反例否定 |
| 20 | 方格 z=4 作干净临界宿主 | **D** | Ellenbroek–Mao 2011 | 混合一阶/二阶 |
| 21 | “edge of chaos 必然最优” | **D** | Carroll 2020 | 已反驳 |
| 22 | “τ ~ \|ΔT\|^{−2.42} 已在本体系证实” | **D** | 仓库自述 | ν 借自文献、z=2 属假设 |

---

## 10. 对索网项目的具体判断

### 10.1 两个秩数的物理身份（先把事实钉死）

- **`rank = 2N − 2L`（方格，L=8 → 112，零空间维数 16）**
  与 Mao–Xu–Lubensky (2010) 的描述逐字对应：中心力方格“每行每列各有一个零模”，共 `L + L = 2L` 个。
  → 这 16 个零模是**行/列剪切型边界模**，数目 `~L`（二维下 `~L^{d−1}`），即**亚广延**。它们在 `L → ∞` 时相对测度趋于零，但在**任何有限 L 都存在**，且**不需要任何控制参数**。
  → 正确归属：**临界配位（z = 2d）格点的 Maxwell 理论 + 拓扑边界模**（Lubensky et al. 2015；Kane–Lubensky 2014）。
- **`rank = 2N − 2`（三角格，L=8 → 126，零空间维数 2）**
  只有 2 个零模 = 两个平移。**注意：中心力网络的自由边界还应有一个整体转动零模（应为 2N−3）**。得到 2N−2 通常意味着用了**周期边界**（环面上转动不是允许的位移场），或显式投影掉了转动。**这条必须核对**：若方格用自由边界、三角格用周期边界，两个数不可直接对比，`2N−2L` 与 `2N−2` 的“对比图”也就不成立。

### 10.2 “属于重整化群”是否成立

**不成立（就现有证据而言）。** 理由按重要性排序：

1. **没有控制参数。** RG 要求存在一个可调量把体系推向临界点；`2N−2L` 在固定 z=4 下对任意 L 都成立，没有“临界 p”可言。
2. **没有发散长度。** 软模数 `~L`（亚广延）对应的是**边界效应**，不是体关联长度。要得到发散长度，必须引入斜撑比例 P，此时 `l* ~ P^{−1}`（Mao–Xu–Lubensky，平均场级）。
3. **没有标度变换。** 没有做“2×2 分块 → 等效网络 → 是否同族”的检验。规则三角格分块后配位数改变、边界条件改变、单边约束改变，**不同族**，RG 流无定义。
4. **计数不是变换。** 秩/零模数是线性代数不变量，不含粗粒化与重标度。
5. **d_f 用错对象。** 仓库 `d_f = ln k / ln(1/r) = 1.4148` 是**边界环系的相似维数**；环的并集 Hausdorff 维数为 1（仓库自己在 `docs/CRITICAL_CONCLUSIONS.md` A1 已指出）。它不是“索网网络的维数”，不能作为分形 RG 的入口参数。

**可以成立的较弱表述（建议论文里就这么写）：**

> 该索网的力学行为属于**临界配位（Maxwell）格点 / 边缘刚性网络**这一物理类别；在等静定点附近，其低能谱与弹性响应由亚广延软模与（若引入无序斜撑）发散长度 `l* ~ P^{−1}` 控制。是否构成**临界现象**并因而可用重整化群处理，取决于能否测到发散的关联长度与标度坍缩——这是本项目尚未完成的可证伪检验。

### 10.3 若要用 RG，必须满足的可测条件（缺一不可）

| # | 条件 | 具体可测量 | 现在的状态 |
|---|---|---|---|
| C1 | **单一控制参数**，可扫过临界值 | 斜撑/次近邻键比例 P；或键稀释 p；或预张力比 T/T_c | **缺**：目前只在固定几何（z=4 / z=6）算了一次秩 |
| C2 | **关联长度 ξ 发散** | 位移相关函数 `⟨u(0)·u(r)⟩` 的衰减长度；或软模局域化长度；或刚性团簇的连通相关长度 | **缺**：从未测过 |
| C3 | **标度指数**并满足 hyperscaling | β, ν, D_f（`D_f = 2 − β/ν`）、动力学 z | **缺**：只有文献值，且已过时（ν: 1.21 → 1.1694） |
| C4 | **坍缩图**跨 ≥1.5 十倍程、≥4 个 L、定量 S 指标 | `L^{β/ν} P_rigid` vs `(p−p_c)L^{1/ν}` | **缺**：只有 L=8 一个尺寸 |
| C5 | **无关算子检验**（普适性） | 加弯曲刚度 κ_b / 阻尼 / 改单边阈值后指数是否漂移 | **缺**：H3 只列为假设 |
| C6 | **对数修正检验**（因 d_u=2） | 纯幂律 vs 带 log 修正的 ansatz，比 S 值 | **缺**：尚无 |
| C7 | **与动力学/记忆量的联动** | IPC 谱在工作点扫描下与 ξ（或 ΔZ）的关系 | **缺**：只有单一工作点的 MC |

### 10.4 现在最该补的四件事（按性价比排序）

1. **L 扫描 + 控制参数扫描 + pebble game 判定**：把 `P_rigid(p, L)` 在 `L ∈ {8..64}`、`p ∈ [0.5, 0.8]` 上算出来，直接与 `p_c = 0.6602741` 对照。这一步不需要任何新理论，纯算力。
2. **ξ 的测量**：从位移场的两点相关或软模参与比（IPR）提取局域化长度，看它是否随 `(p − p_c)` 发散。**这是“有没有临界”的唯一硬证据。**
3. **负对照**：用同一管线跑完美方格 z=4。若方格也“坍缩得很好”，说明管线有假阳性——这一步能省掉后面的所有错误。
4. **IPC 全谱**（而非单一 MC）：在工作点扫描下看记忆容量的**谱形状**是否随临界性改变（Dambre et al. 2012 的正交分解）。

### 10.5 与仓库既有结论的冲突（需同步修订）

| 条目 | 仓库现值 | 本报告核验值 / 建议 | 出处 |
|---|---|---|---|
| 刚性渗流 ν | `1.21 ± 0.06` | **`1.1694(8)`** | Javerzat–Notarmuzi, PRX 16, 031032 (2026) |
| 刚性渗流 D_f | 未给 / 1.86 | **`1.8423(7)`** | 同上 |
| 刚性渗流 p_c | `0.6602` | **`0.6602741(4)`** | 同上 |
| β | `0.18 ± 0.02` | **可保留**：由新值反解 `β = ν(2−D_f) = 1.1694 × 0.1577 ≈ 0.184`，与 0.18 自洽 → 只需更新 ν 与 D_f。但**必须注明 β 是 `P_∞` 的指数**；backbone 指数是另一个量（0.25，Moukarzel–Duxbury），两者不可混用 | Javerzat–Notarmuzi 2026；Moukarzel–Duxbury 1999 |
| 临界慢化 `τ ~ \|ΔT\|^{−2.42}` | 当作结论使用 | 属**推演**（ν=1.21 × z=2），非本体系测量；ν 更新后应为 2.339，且 z=2 无依据 → 标注为假设 | 仓库 D1/D4 |
| `d_f = 1.4148` | 用于分形论证 | 是边界相似维数，环并集 Hausdorff 维数为 1；不可作为网络维数 | 仓库 A1 已指出 |

---

## 11. 一句话版本（可直接进论文）

> 现有索网结构在固定配位下表现出的亚广延软模（`2N−2L`）与等静定（`2N−2`）属于临界配位格点的 Maxwell 计数与边界模物理，**不构成重整化群意义下的临界现象**；若要通过引入斜撑无序把体系调到刚性渗流临界点，则可按有限尺寸标定与标度坍缩的既定流程检验，并须注意二维是刚性转变的上层临界维度（存在对数修正），以及弹性指数本身不具普适性。

---

## 12. 参考文献（按主题；`✔` 已核验 / `≈` 部分核验 / `✗` 未核验）

### Wilson 型 RG

| 文献 | 标识 | 状态 |
|---|---|---|
| K. G. Wilson, *Renormalization Group and Critical Phenomena. I*, Phys. Rev. B **4**, 3174 (1971) | doi:10.1103/PhysRevB.4.3174 | ✔ |
| K. G. Wilson, *… II*, Phys. Rev. B **4**, 3184 (1971) | doi:10.1103/PhysRevB.4.3184 | ✔ |
| K. G. Wilson, J. Kogut, *The renormalization group and the ε expansion*, Phys. Rep. **12**, 75 (1974) | doi:10.1016/0370-1573(74)90023-4 | ✔ |
| K. G. Wilson, *The renormalization group and critical phenomena*, Rev. Mod. Phys. **55**, 583 (1983) | doi:10.1103/RevModPhys.55.583 | ✔ |
| N. Goldenfeld, *Lectures on Phase Transitions and the RG*, CRC Press | doi:10.1201/9780429493492 | ✔ |
| J. Cardy, *Scaling and Renormalization in Statistical Physics*, CUP (1996) | doi:10.1017/cbo9781316036440 | ✔ |

### 抽稀 / 分层 / 实空间 RG 与弹簧网络

| 文献 | 标识 | 状态 |
|---|---|---|
| L. P. Kadanoff, *Notes on Migdal's recursion formulas*, Ann. Phys. **100**, 359 (1976) | doi:10.1016/0003-4916(76)90066-x | ✔ |
| A. A. Migdal, ZhETF **69**, 1457 (1975) [Sov. Phys. JETP **42**, 743 (1976)] | 无 DOI | **✗ 未能核验** |
| R. B. Stinchcombe, M. F. Thorpe, *RG treatment of rigidity percolation*, arXiv:1107.4982 | arXiv:1107.4982 | ≈（期刊版未核验） |
| J. Barré, *Hierarchical models of rigidity percolation*, Phys. Rev. E **80**, 061108 (2009) | doi:10.1103/PhysRevE.80.061108 | ✔ |
| J. Barré, *Combinatorial Models of Rigidity and Renormalization*, J. Stat. Phys. **146**, 359 (2011) | doi:10.1007/s10955-011-0394-5 | ✔ |
| C. Monthus, T. Garel, *Random elastic networks: strong disorder RG approach*, J. Phys. A **44**, 085001 (2011) | doi:10.1088/1751-8113/44/8/085001 | ✔ |
| S. Arzash, A. Gannavarapu, F. C. MacKintosh, *Mechanical criticality of fiber networks at a finite temperature*, Phys. Rev. E **108**, 054403 (2023) | doi:10.1103/PhysRevE.108.054403 | ✔ |

### 刚性渗流 / 等静定 / jamming

| 文献 | 标识 | 状态 |
|---|---|---|
| J. C. Maxwell, *On the calculation of the equilibrium and stiffness of frames*, Phil. Mag. **27**, 294 (1864) | doi:10.1080/14786446408643668 | ✔ |
| C. R. Calladine, *Buckminster Fuller's “Tensegrity” structures and Clerk Maxwell's rules…*, Int. J. Solids Struct. **14**, 161 (1978) | doi:10.1016/0020-7683(78)90052-5 | ✔ |
| M. F. Thorpe, *Continuous deformations in random networks*, J. Non-Cryst. Solids **57**, 355 (1983) | doi:10.1016/0022-3093(83)90424-6 | ✔ |
| J. C. Phillips, M. F. Thorpe, *Constraint theory, vector percolation and glass formation*, Solid State Commun. **53**, 699 (1985) | doi:10.1016/0038-1098(85)90381-3 | ✔ |
| D. J. Jacobs, M. F. Thorpe, *Generic Rigidity Percolation: The Pebble Game*, Phys. Rev. Lett. **75**, 4051 (1995) | doi:10.1103/PhysRevLett.75.4051 | ✔ |
| C. F. Moukarzel, P. M. Duxbury, *Comparison of rigidity and connectivity percolation in 2D*, Phys. Rev. E **59**, 2614 (1999) | doi:10.1103/PhysRevE.59.2614 | ✔ |
| M. V. Chubynsky, M. F. Thorpe, *Algorithms for 3D rigidity analysis…*, Phys. Rev. E **76**, 041135 (2007) | doi:10.1103/PhysRevE.76.041135 | ✔ |
| X. Mao, N. Xu, T. C. Lubensky, *Soft modes and elasticity of nearly isostatic lattices*, Phys. Rev. Lett. **104**, 085504 (2010) | doi:10.1103/PhysRevLett.104.085504 | ✔ |
| W. G. Ellenbroek, X. Mao, *Rigidity percolation on the square lattice*, EPL **96**, 54002 (2011) | doi:10.1209/0295-5075/96/54002 | ✔ |
| T. C. Lubensky, C. L. Kane, X. Mao, A. Souslov, K. Sun, *Phonons and elasticity in critically coordinated lattices*, Rep. Prog. Phys. **78**, 073901 (2015); corrigendum **78**, 109501 | doi:10.1088/0034-4885/78/7/073901 | ✔ |
| C. L. Kane, T. C. Lubensky, *Topological boundary modes in isostatic lattices*, Nature Physics **10**, 39 (2014) | doi:10.1038/nphys2835 | ✔ |
| A. J. Liu, S. R. Nagel, *Jamming is not just cool any more*, Nature **396**, 21 (1998) | doi:10.1038/23819 | ✔ |
| C. S. O'Hern, L. E. Silbert, A. J. Liu, S. R. Nagel, *Jamming at zero temperature and zero applied stress*, Phys. Rev. E **68**, 011306 (2003) | doi:10.1103/PhysRevE.68.011306 | ✔ |
| M. Wyart, S. R. Nagel, T. A. Witten, *Geometric origin of excess low-frequency vibrational modes…*, EPL **72**, 486 (2005) | doi:10.1209/epl/i2005-10245-5 | ✔ |
| G. Parisi, F. Zamponi, *Mean-field theory of hard sphere glasses and jamming*, Rev. Mod. Phys. **82**, 789 (2010) | doi:10.1103/RevModPhys.82.789 | ✔ |
| W. G. Ellenbroek, Z. Zeravcic, W. van Saarloos, M. van Hecke, *Non-affine response: jammed packings vs. spring networks*, EPL **87**, 34004 (2009) | doi:10.1209/0295-5075/87/34004 | ✔ |
| B. P. Tighe, *Floppiness, cutting, and freezing: Dynamic critical scaling near isostaticity*, Phys. Rev. Lett. **109**, 168303 (2012) | doi:10.1103/PhysRevLett.109.168303 | ✔ |
| N. Javerzat, M. Bouzid, *Evidences of conformal invariance in 2d rigidity percolation*, Phys. Rev. Lett. **130**, 268201 (2023) | doi:10.1103/PhysRevLett.130.268201 | ✔ |
| N. Javerzat, *Schramm–Loewner evolution in 2d rigidity percolation*, Phys. Rev. Lett. **132**, 018201 (2024) | doi:10.1103/PhysRevLett.132.018201 | ✔ |
| N. Javerzat, D. Notarmuzi, *Fast Algorithm for 2D Rigidity Percolation*, Phys. Rev. X **16**, 031032 (2026) | doi:10.1103/sv88-j2wj | ✔ |
| K. Liu, S. Henkes, J. M. Schwarz, *Frictional rigidity percolation and minimal rigidity proliferation*, Phys. Rev. X **9**, 021006 (2019) | doi:10.1103/PhysRevX.9.021006 | ✔ |
| S. J. Thornton, D. B. Liarte, I. Cohen, J. P. Sethna, *Universal scaling solution for a rigidity transition: RG flows near the upper critical dimension*, Phys. Rev. E **111**, 045508 (2025) | doi:10.1103/PhysRevE.111.045508 | ✔ |

### 分形力学 / 反常弹性

| 文献 | 标识 | 状态 |
|---|---|---|
| S. Alexander, R. Orbach, *Density of states on fractals: « fractons »*, J. Physique Lett. **43**, L625 (1982) | doi:10.1051/jphyslet:019820043017062500 | ✔ |
| Y. Kantor, I. Webman, *Elastic Properties of Random Percolating Systems*, Phys. Rev. Lett. **52**, 1891 (1984) | doi:10.1103/PhysRevLett.52.1891 | ✔ |
| T. Nakayama, K. Yakubo, R. L. Orbach, *Dynamical properties of fractal networks*, Rev. Mod. Phys. **66**, 381 (1994) | doi:10.1103/RevModPhys.66.381 | ✔ |
| D. A. Head, F. C. MacKintosh, A. J. Levine, *Non-universality of elastic exponents in random bond-bending networks*, Phys. Rev. E **68**, 025101(R) (2003) | doi:10.1103/PhysRevE.68.025101 | ✔ |
| D. Head, *Viscoelastic scaling regimes for marginally-rigid fractal spring networks*, Phys. Rev. Lett. **129**, 018001 (2022) | doi:10.1103/PhysRevLett.129.018001 | ✔ |
| A. Karakoulaki, D. Head, *Distinct viscoelastic scaling for isostatic spring networks of the same fractal dimension*, arXiv:2208.02026 (2022) | arXiv:2208.02026 | ≈（期刊版未核验） |

### 标度坍缩 / 有限尺寸标定

| 文献 | 标识 | 状态 |
|---|---|---|
| M. E. Fisher, M. N. Barber, *Scaling Theory for Finite-Size Effects in the Critical Region*, Phys. Rev. Lett. **28**, 1516 (1972) | doi:10.1103/PhysRevLett.28.1516 | ✔ |
| S. M. Bhattacharjee, F. Seno, *A Measure of data-collapse for scaling*, J. Phys. A **34**, 6375 (2001) | doi:10.1088/0305-4470/34/33/302 | ✔ |
| C. P. Goodrich, A. J. Liu, J. P. Sethna, *Scaling theory for the jamming transition*, arXiv:1510.03469 (2015) | arXiv:1510.03469 | ≈（期刊版未核验） |

### 储备池 / 临界性 / 深度学习

| 文献 | 标识 | 状态 |
|---|---|---|
| N. Bertschinger, T. Natschläger, *Real-Time Computation at the Edge of Chaos in RNNs*, Neural Comput. **16**, 1413 (2004) | doi:10.1162/089976604323057443 | ✔ |
| R. Legenstein, W. Maass, *Edge of chaos and prediction of computational performance…*, Neural Networks **20**, 323 (2007) | doi:10.1016/j.neunet.2007.04.017 | ✔ |
| J. Boedecker, O. Obst, J. T. Lizier, N. M. Mayer, M. Asada, *Information processing in echo state networks at the edge of chaos*, Theory in Biosci. **131**, 205 (2012) | doi:10.1007/s12064-011-0146-8 | ✔ |
| J. Dambre, D. Verstraeten, B. Schrauwen, S. Massar, *Information Processing Capacity of Dynamical Systems*, Sci. Rep. **2**, 514 (2012) | doi:10.1038/srep00514 | ✔ |
| T. L. Carroll, *Do Reservoir Computers Work Best at the Edge of Chaos?*, Chaos **30**, 121109 (2020) | doi:10.1063/5.0038163 | ✔ |
| G. Tanaka et al., *Recent advances in physical reservoir computing: A review*, Neural Networks **115**, 100 (2019) | doi:10.1016/j.neunet.2019.03.005 | ✔ |
| J. Haruna, R. Toshio, N. Nakano, *Path integral approach to universal dynamics of reservoir computers*, arXiv:2112.01886 (2021) | arXiv:2112.01886 | ≈（期刊版未核验） |
| G. B. Morales, S. Di Santo, M. A. Muñoz, *…from criticality to optimal representations*, arXiv:2307.10669 (2023) | arXiv:2307.10669 | ≈（期刊版未核验） |
| P. Mehta, D. J. Schwab, *An exact mapping between the Variational RG and Deep Learning*, arXiv:1410.3831 (2014) | arXiv:1410.3831 | ≈（**无期刊版本**） |
| H. W. Lin, M. Tegmark, D. Rolnick, *Why does deep and cheap learning work so well?*, J. Stat. Phys. **168**, 1223 (2017) | doi:10.1007/s10955-017-1836-5 | ✔ |
| D. J. Schwab, P. Mehta, *Comment on “Why does deep and cheap learning work so well?”*, arXiv:1609.03541 (2016) | arXiv:1609.03541 | ≈ |
| M. Koch-Janusz, Z. Ringel, *Mutual Information, Neural Networks and the RG*, Nature Physics **14**, 578 (2018) | doi:10.1038/s41567-018-0081-4 | ✔ |

---

## 13. 本报告的方法学边界（自我限定）

- 所有 `✔` 条目经 arXiv / OpenAlex API 核对**标题、作者、刊名、卷、页、年、DOI**；卷页以 API 返回为准。
- `≈` 表示仅预印本可核验，或期刊版信息无法用 API 确认；**引用时须标为预印本**。
- `✗` 条目（Migdal 1975）**不得作为独立引用依据**；请改引 Kadanoff (1976)。
- **未做的事**：未重复计算仓库的 L=8 秩数（112 / 126），只核对了其物理身份与边界条件一致性；未复现任何文献的数值。
- 文献检索截止 2026-12-20。

DeepSeek
