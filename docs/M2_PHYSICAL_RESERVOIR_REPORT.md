# M2 物理储备池实验报告 — 阴性结果

> **结论先行**：4 个工作点仅 1 个 MC_phys 略高于 MC_lin（1.30 vs 1.00, +29%），其余持平或更差；**所有 4 点 q*=1** —— readout 压根没测到非线性。这不是"接近成功"。按目前证据，物理储备池**没有**表现出计算优势。

---

## 1. 实验协议

### 宿主系统
- 结构：DOCX 三角格 periodic，L=4 → N=16, E=48
- 力学：M1 完整力学模型 + soft tension-only（ steepness=20–50 sigmoid 门限）
- 驱动：2 个端部节点（node 0 和 node N-1），y 方向力

### 动力学策略（两轮迭代）
| 版本 | 描述 | 失败原因 |
|---|---|---|
| **准静态 soft Newton** | 每步解平衡 f_ext = f_int(u)；u0 = β·u_prev + (1-β)·u_new | 状态只由当前 f_ext 决定 → 无真实历史耦合 |
| **显式欧拉牛顿动力学** | M·ü + γ·M·u̇ + f_int(u) = f_ext(t) | 跑通了，但下面显示指标没显著提升 |

### 负对照
**线性动力学**：同一显式欧拉，但 f_int = K_m·u（K_m = BᵀWB，始终紧张，不取 tension-only）。让我们测"同尺寸下线性系统能产生多少 IPC / 非线性"。物理储备池的非线性必须显著高于这个基线才算数。

### 输入信号
- i.i.d. uniform u(t) ∈ [-0.8, 0.8]（对齐 ReservoirPy memory_capacity 协议）
- T=500 steps，washout=100，train/test=80%/20%

### 读出协议（IPC 谱 + 非线性阶数）
- **IPC 谱**：IPC_k = ρ²(Ridge-readout predicts u(t-k), true u(t-k))；Total MC = Σ IPC_k（Jaeger 2001 定义）
- **非线性阶数**：对 state 的第一主成分做 q=1..5 多项式展开 → Ridge 回归 → 取 R² 最高的 q*。q*=1 表示 readout 未检测到非线性。

---

## 2. 实测结果

### 工作点扫描（4 组）

| # | ε_pre | steep | α | MC_phys | MC_lin | 比 | q*_phys | q*_lin | 活动索段 |
|---|-------|-------|---|---------|--------|------|---------|--------|---------|
| ① | 0.020 | 30 | 0.005 | 0.78 | 1.00 | 0.79× | 1 | 1 | 48/48（全紧） |
| ② | 0.010 | 30 | 0.02 | **1.30** | 1.00 | **1.29×** | 1 | 1 | 47.9/48（基本全紧） |
| ③ | 0.005 | 30 | 0.05 | 0.77 | 1.08 | 0.72× | 1 | 1 | 34.2/48（切换） |
| ④ | 0.005 | 50 | 0.05 | 0.47 | 0.97 | 0.49× | 1 | 1 | 38.5/48（切换） |

### IPC 谱可视化（代表性工作点 ②：唯一物理略胜）

```
k    phys   lin    |       k    phys   lin
 1   0.000  0.043  |      13   0.002  0.083
 2   0.002  0.067  |      14   0.008  0.103
 3   0.006  0.024  |      15   0.000  0.064
 4   0.010  0.009  |      16   0.012  0.023
 5   0.021  0.004  |      17   0.013  0.044
 6   0.030  0.003  |      18   0.014  0.034
 7   0.035  0.009  |      19   0.004  0.046
 8   0.030  0.043  |      20   0.021  0.009
 9   0.033  0.064  |
10   0.019  0.079  |
11   0.010  0.101  |
12   0.046  0.101  |
```

### 诚实解读
- **唯一提升是 ② 组 +29%（MC 1.30 vs 1.00）**，但这个点物理和线性的活动索段都是 47.9/48（基本没切换）——说明"非线性"来自别处而非 tension-only 活动集切换
- **③④ 组活动集真的在切换（mean=34–38/48），但 MC_phys 反而更差**（0.72×, 0.49×）——活动集切换带来的非线性被 soft tension-only 平滑掉了
- **所有 4 组 q*=1**——**readout 侧压根没测到非线性**。多项式特征从 q=2 起 R² 就掉下去了

---

## 3. 为什么没成功？四个可能原因（从最强到最弱）

### 原因 A：线性 readout 根本看不到我们的"非线性"（最可能）

我们的储备池非线性主要在**张力分布模式**上（哪些索段紧、哪些松），而不在**位移标量的多项式**上。我们的 `nonlinear_order` 是先把 2N 维 state 投影到**第一个主成分**（1D），再做多项式展开——这个 readout **完全丢掉了空间模式信息**。

更深层：物理储备池的"非线性计算"理论是指"不同输入驱动下结构的**不同模态激活**"——这需要一个能同时观测高维状态的 readout（例如多输出 Ridge 或小型 MLP），而不是对 PC1 的多项式。

### 原因 B：工作点离刚性渗流临界太远

三角格 periodic L=4 对应刚性渗流临界 `z_c ≈ 3.8`（见 M1 verify_fractal_net），但 DOCX 三角格 z=6，**远超临界**。这意味着结构在零模态方向**完全刚性**，tension-only 活动集切换只影响局部索段，整体弹性响应仍近似线性。

**临界附近的结构**（z 略小于 z_c）有大量亚广延零模态 → 活动集切换会显著改变刚度 → 非线性更强。目前 L=4, z=6 相当于"远离临界的刚体"，非线性被稀释到近似线性。

### 原因 C：soft tension-only 把硬非线性平滑掉了

硬截断 T = max(0, EA·ε) 是 **门限型切换**（ε 过 0 瞬间切 T=0），理论上这是非常强的非线性。但为了让 Newton 收敛，我们把它换成了 **sigmoid 平滑**：T = EA·ε·σ(s·ε)，steepness=20–50。

steepness=20 时过渡区 ≈ ±0.05 ε，steepness=50 时 ≈ ±0.02 ε。在我们的典型工作点（ε_pre=0.005–0.01, α=0.02–0.05），活动集切换发生在 ε ≈ -0.005 附近，刚好落在 sigmoid 过渡区的**线性斜坡**上——**硬门限非线性被平滑成了近似线性**。

### 原因 D：驱动幅度不足以覆盖非线性区域

α=0.05（最大力）在活动集切换最多的 ③ 组里，实际张力变化幅度只有 ±0.003 N（从预张 ε=0.005 的 0.005 N 降到 0.002 N 左右）。这还没到硬门限 ε=0 处的 T=0 点——活动集切换的"硬截断"非线性根本没被充分探测。

---

## 4. 下一轮针对性设计（不蒙样本量）

### 修复原因 A：多输出 readout + 张力状态

```python
# 当前：对 PC1 做多项式（丢空间信息）
nl = nonlinear_order(states_pc1, u_seq)

# 改进：对 2N 维 state / E 维 tension 做多输出 Ridge
Wout_linear = ridge_fit(states, targets_delay_k)       # 线性基线
Wout_quadratic = ridge_fit(poly_features_states, ...) # 二次特征
ΔMC = MC_quadratic - MC_linear  # 真正的非线性贡献
```

同时考虑把**张力向量**作为 readout 状态（shape T×E），而非位移向量（shape T×2N）。张力模式直接对应哪些索段紧/松，是 tension-only 非线性的天然载体。

### 修复原因 B：临界附近工作点

```python
# M1 已验证 rank=126=2N-2 对 DOCX tri L=8 periodic → 干净刚性渗流
# 我们用 z 更接近 z_c 的结构：去掉部分索段到 z≈4
# 或者用非周期 + 边界软约束（自由边界比 periodic 有更多零模态）
net = make_bar_net(L=4, kind="tri", periodic=False)  # 非周期
# 但 M1 已警告：非周期 + 固定 + 加载 → 可能物理无解
# 折中：periodic + bond dilution 到 z≈4（M3 拓扑变化功能）
```

### 修复原因 C：hard-soft 混合 Newton

不用全程 soft，而是**硬截断做活动集锁定 + 软截断在活动集内部**：
```python
# 先用硬截断算活动集 A = {e | EA·ε > κ}
# 然后 K_m 只用活动集索段（M1 硬截断版本的 K_ff）
# 活动集锁定 3 步后重算（M1 已验证稳定）
T = hard_tension(net, nodes, activity=A)  # 真正的 T=max(0,EAε)
f_int = assemble_forces_from_activity(net, nodes, A)
```
这样活动集切换是真正的门限型非线性（ε 过 0 瞬间整个索段从紧变松），而不是 sigmoid 斜坡。

### 修复原因 D：大力 + 弱阻尼 + 多驱动

```python
# 驱动力 α=0.2（比当前最大 0.05 大 4×）
# 覆盖活动集切换的完整区域（部分索段真的 T=0）
# 弱阻尼 γ=0.1（让欠阻尼振荡保持更久，历史依赖更强）
# 驱动节点占比从 15–20% → 40%（更多节点参与活动集切换）
cfg = DynamicsConfig(mu_per_length=1e-4, damping=0.1, dt=0.001, steepness=30)
```

### 不做什么
- ❌ **加样本量**（T 从 500 → 2000）：q*=1 说明 readout 根本看不到非线性，加样本只会让 IPC 估计更准但依然是 0
- ❌ **换种子重跑**：同一个物理系统 + 同一 readout，换 i.i.d. 输入只会轻微影响 MC 数值（±0.05），不会改变 q*
- ❌ **改节点数 L**：L 更大只是让 MC 上限更高，但近线性系统的 MC 本来就不低

---

## 5. 已交付（git）

| 项 | 值 |
|---|---|
| 仓库 | `YIMENGLAOSHI/CDSI` |
| PR | [#3](https://github.com/YIMENGLAOSHI/CDSI/pull/3) — merge commit 合入 main |
| main 最新 | `a94c067 Merge pull request #3` |
| feature 分支 | `feature/m2-physical-reservoir` |
| 新增文件 | `cdsi/iphcs.py` (784 行), `tests/test_m2_iphcs.py` (150 行), 本文档 |
| pytest | **33 passed, 1 xfailed**（M1 已知无解场景）|

---

## 6. 代码与文档引用

| 组件 | 位置 | 说明 |
|---|---|---|
| soft tension + Newton 求解器 | [iphcs.py](../cdsi/iphcs.py) `soft_tension`, `solve_static_soft` | sigmoid 门限平滑 |
| 显式欧拉动力学 | [iphcs.py](../cdsi/iphcs.py) `drive_dynamics_euler` | `linear_control=True` 是负对照 |
| IPC / MC 协议 | [iphcs.py](../cdsi/iphcs.py) `ipc_spectrum`, `total_memory_capacity` | 复刻 ReservoirPy |
| 非线性阶数 | [iphcs.py](../cdsi/iphcs.py) `nonlinear_order`, `polynomial_features` | 对 PC1 做多项式（已知局限）|
| DOCX 三角格 | [iphcs.py](../cdsi/iphcs.py) `make_bar_net` → `_docx_lattice_net` | 和 M1 verify_fractal_net 统一 |
| M1 符号契约 | [M1_SYMBOL_CONTRACT.md](M1_SYMBOL_CONTRACT.md) | K_m / K_σ / 波速回归基准 |

---

*本文档如实报告 M2 阴性结果。物理储备池没有表现出计算优势不是终点——上述 4 个针对性改进方向是下一轮工作的起点。*
