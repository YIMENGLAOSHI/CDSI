# CDSI — Constraint-Driven Self-Organizing Intelligence

> [!NOTE]
> **📌 仓库状态** · 🟢 活跃 · `Python` · 最近推送 2026-12-24 · 提交历史见 [commits](https://github.com/YIMENGLAOSHI/CDSI/commits/main) · **千界花园 · 研究线**
> 🏠 [账户主页](https://github.com/YIMENGLAOSHI) ｜ 🗂 [全目录 garden-index](https://github.com/YIMENGLAOSHI/garden-index) ｜ 📜 [运营登记 garden-registry](https://github.com/YIMENGLAOSHI/garden-registry)

> **Open Paradigm Engine（开放式自组织智能与科学范式生成引擎）** ｜ 通用约束驱动的自组织智能与范式生成系统

完整定位、三层次、六种转换能力、十个算子定义见 [`docs/CHARTER.md`](docs/CHARTER.md)（原文一字不改）、[`docs/operators.md`](docs/operators.md)、[`docs/schemas.md`](docs/schemas.md)、[`docs/metrics.md`](docs/metrics.md)。

## 诚实声明

> **当前 CDSI 处于 CHARTER 定义的第一层（具体技术系统），第二层（通用生成机制）与第三层（范式生成系统）尚未实现。六项评价指标（迁移、组合、生成、证伪、扩展效率、累积）当前全部为未评估。任何「CDSI 已具备范式生成能力」的表述都不成立。**

## 项目定位（范式生成视角）

CDSI 的真正意义，不在于它最终制造出什么样的索网、分形材料或物理储备池，而在于它能否成为一种**可迁移、可组合、可递归扩展的科学与智能生成范式**。

- **一般项目的路径**：提出一个问题 → 设计一个模型 → 优化一个装置 → 解决一个具体任务
- **CDSI 的目标路径**：提出一组生成原理 → 建立可组合的系统机制 → 在不同学科中迁移 → 产生新的结构、算法、理论和技术 → 将新发现反馈到生成原理中

分形索网只是最初的研究入口，不是项目的边界。

**最终定位**（CHARTER 原文）：> CDSI — Open Paradigm Engine，开放式自组织智能与科学范式生成引擎。核心使命是建立一套能抽象共同原理、跨领域转换、组合复杂机制、生成新理论、验证新假设并持续进化的开放式智能研究体系；基本哲学是不将任何一种结构、算法、材料、学科或智能形态视为最终边界；发展目标是从解决问题到生成方法、再到生成新的研究范式。评价标准不再主要是增加了多少代码、模型、功能，而是是否扩大了可探索的知识空间。

## 项目定位（第一层技术系统视角）

柔性索网物理智能研究平台。把**约束驱动的自组织动力学**（分形层级、刚性渗流临界、单边约束）与**物理储备池计算 / GNN 代理 / 逆设计**三类 AI 范式放在同一张桌面上验证，用 MuJoCo 数值仿真 + 最终台架实测的证据链区分「AI 在物理外面跳舞」和「AI 嵌进物理内核」。

**一句话**：在受约束的非线性物理网络中，通过可调预张力 / 边界条件产生可观测、可重复、具有短期记忆的高维动力学，以低成本读出器（线性 / 浅层）完成时序任务，并与 GNN 代理、MPC 控制和 LLM 任务编排形成闭环。

**不是**：火箭捕获装置控制代码、可工作的物理智能硬件实现。Lab 原型明确标注 *research prototype; not validated physical hardware*。安全关键用途需独立机械设计审查、失效安全设计、专业实验室验证（Lab README 安全边界）。

**差异化**（来自 Lab TECHNICAL_REVIEW / LITERATURE）：物理储备池并非空白领域。潜在差异化方向是**可调预张力的张力单边网络 + 多模态自感知 + 可重复的临界 / 非临界工作点比较 + 结构韧性与任务性能联合评测**。

## 总纲与已有材料的冲突

> CHARTER 总纲是**定位升级**，不改变第一层（具体技术系统）的事实基础。以下是总纲与已有代码 / 材料之间实际存在的冲突或张力，**不做调和**，直接列清。

### 冲突 1：CHARTER 的「六个层次化阶段」与 ROADMAP 的 M0–M5 两轴

CHARTER 定义了**三层 → 六能力 → 十算子 → 六组织**的四层立体结构；Lab 原型和 DOCX / HTML 蓝图采用的是**线性 M0 → M5** 阶段推进。两者**不矛盾但不同构**：M0–M5 是第一层内部的技术推进顺序；三层 → 六能力是**跨层次**的质量提升判据。当前做法：先跑 M0–M5 完成第一层的技术系统，同时逐步填充第二层和第三层的空壳（operators.md 的结构化定义）。不要假装两者同时推进。

### 冲突 2：CHARTER 要求「范式生成」，而当前没有任何自动生成能力

CHARTER 定义的第三层「范式生成系统」需要：自动生成候选结构 / 理论 / 算法 → 形式化一致性检查 → 仿真验证 → 反例搜索 → 知识图谱更新。当前 CDSI：
- 反例搜索完全是**人工**的（方格证伪、cycle_rank ≠ b₁ 发现、MIC 缺失发现）
- 知识图谱是**手工 Markdown**（CRITICAL_CONCLUSIONS.md 的表格）
- 算子库全部是 **empty_shell**（operators.md 的结构化定义模板）
- 任何声称「已具备范式生成能力」都是谎言

### 冲突 3：CHARTER 的「累积能力」需要知识图谱，当前没有

CHARTER 的**六项评价指标中最重要的累积能力**要求：KnowledgeGraph 成为单一事实来源；任何新理论必须引用已证伪的替代理论；每次创新的有效知识增量可量化。当前 CDSI：
- 已有「被证伪知识仍保留」的人工做法（方格 / cycle_rank / MIC 三个已证伪案例都在 CRITICAL_CONCLUSIONS.md 里作为对照案例保留）
- 但没有机器可查询的知识图谱，所有「引用」都是 Markdown 链接而非结构化

### 冲突 4：CHARTER 的「十种算子」与 Lab 原型的模块边界不对应

Lab 原型有 geometry / mechanics / observability / reservoir / experiment 五个模块；CHARTER 定义的十个算子（抽象、降维、升维、递归、耦合、对偶、拓扑、涌现、进化、证伪）是**跨模块的**。例如：
- 递归算子 = geometry.py 的 iter_rings + max_rings 防护
- 耦合算子 = mechanics.py × observability.py（活动边统计 + FIM）
- 拓扑算子 = 无实现（DOCX experiment_c 用 cycle_rank 代替 b₁ 被发现错误）
- 证伪算子 = 无自动实现（方格被证伪是人工发现）

当前 operators.md 已经明确标注了每个算子的代码位置 / 验证状态，不强行把模块名改算子名。

### 冲突 5：CHARTER 「远期五方向」（自组织计算宇宙等）与 HTML 蓝图「止损线」的张力

CHARTER 提出的远期方向（自组织计算宇宙、开放式创新引擎等）需要极长期投入；HTML 蓝图和 ROADMAP.md 各阶段都明确写了**止损线**（若 GNN rollout 误差 >30% 退回 POD、若储备池无临界优势放弃、若弯曲刚度对相变无影响放弃临界叙事）。两者**不矛盾**——止损线是第一层内部的工程护栏；远期方向是第三层的探索地平线。若 M1 / M2 触发止损，第一层的叙事降级，第二层 / 第三层推迟或取消。

---

## 组织结构（01–06）

按 CHARTER 定义的六部分建立占位目录。**当前全部为 README + placeholders，无功能性代码**：

| 目录 | CHARTER 命名 | 当前状态 | 说明 |
|------|-------------|---------|------|
| [`01-Paradigm-Core/`](01-Paradigm-Core/) | Paradigm Core | empty_shell | 范式定义、算子组合、评价循环 |
| [`02-Scientific-Knowledge-Graph/`](02-Scientific-Knowledge-Graph/) | Scientific Knowledge Graph | partial（人工） | 手工整理的已证伪 / 已验证知识种子 |
| [`03-Simulation-Discovery/`](03-Simulation-Discovery/) | Simulation & Discovery | partial | verify_fractal_net.py + MuJoCo 骨架 |
| [`04-Intelligence-Factory/`](04-Intelligence-Factory/) | Intelligence Factory | partial | Lab LeakyReservoir + ReservoirPy v0.4.3 |
| [`05-Application-Generator/`](05-Application-Generator/) | Application Generator | empty_shell | 安全关键应用（火箭回收等）**不直接交付** |
| [`06-Verification-Evolution/`](06-Verification-Evolution/) | Verification & Evolution | partial（人工） | 手工反例搜索（方格、cycle_rank、MIC） |

## 目录结构（第一层技术系统）

```
CDSI/
├── 01-Paradigm-Core/            # 第二/三层占位（非功能性）
├── 02-Scientific-Knowledge-Graph/  # 第二/三层占位
├── 03-Simulation-Discovery/     # 第一/二层 仿真与发现
├── 04-Intelligence-Factory/     # 第一/二层 智能系统
├── 05-Application-Generator/    # 第五层占位
├── 06-Verification-Evolution/   # 第一/六层占位
├── cdsi/                        # 第一层 核心研究原型（Lab 迁移）
│   ├── geometry.py                # 分形环层级 + O(1) 解析计数 + max_rings 防护
│   ├── mechanics.py               # 活动边统计代理（非完整求解器）
│   ├── observability.py           # 数值防御型 FIM + 秩/零空间/CRLB 报告
│   ├── reservoir.py               # LeakyReservoir 软件基线
│   └── experiment.py               # 预张力扫描骨架
├── tests/                       # Lab 原型的 9 个单元测试
├── examples/                    # run_demo.py（geometry + reservoir + sweep）
├── docs/                        # 全部文档
│   ├── CHARTER.md                 # ⭐ 总纲原文（一字不改）
│   ├── operators.md               # 十个算子结构化定义（当前全为 empty_shell）
│   ├── schemas.md                 # Paradigm / KnowledgeNode 等类型约束
│   ├── metrics.md                 # 六项评价指标（当前全部未评估）
│   ├── ROADMAP.md                 # M0–M5 + 三层次/六能力当前状态
│   ├── GLOSSARY.md                # 概念界定与术语表
│   ├── CODE_INVENTORY.md          # 已有成果与代码盘点（4 层来源）
│   └── CRITICAL_CONCLUSIONS.md    # A/B/C/D 四档结论 + 材料冲突 + 未解问题
├── scripts/                     # 可复现脚本
│   ├── verify_fractal_net.py        # DOCX 核心数值复算（纯 NumPy，MIC 已修）
│   ├── mujoco_minimal_cable_net.py  # M1 最小 MuJoCo 索网算例（骨架已写）
│   └── run_lab_tests.sh             # Lab 原型测试入口
├── external/                    # 外部依赖（克隆的开源仓库）
│   ├── reservoirpy/       # v0.4.3 储备池基线（Reservoir + Ridge + Model）
│   └── legacy/           # fractal_net.py 原始归档
└── pyproject.toml               # Python 包定义
```

## 材料来源

本仓库由四份材料**从零夯起**：

| 材料 | 来源 | 性质 |
|------|------|------|
| `CDSI-Lab-0.1.0.zip` | 对话存档演化出的研究原型 | 当前仓库骨架（Python 代码 + 3 份技术文档） |
| `柔性索网数值复核、代码审计与 AI 物理创新蓝图.html` | 基于 Python 3.11 真实执行的数值复核 | 补实 Lab 原型的 5 处隐藏物理缺陷、MIC 缺失、单边约束缺失 |
| `无标题文档.docx` | 手工推演的复核报告 + AI × 索网讨论 | verify_fractal_net.py 核心脚本、实验 A/B/C 方案、一周判定实验 |
| `柔性索网与分形临界结构_完整打包.zip` | fractal_net.py 原始脚本 + ERROR_LOG 手工推演 + 对话存档 | 归档（含已废弃的手工错误） |

四份材料之间的冲突已在 `docs/CRITICAL_CONCLUSIONS.md`（B 类）逐条标注，**三方一致版本优先**。

## 当前状态

### 第一层（具体技术系统）

- **M0 完成**：Lab 原型测试 9 passed；verify_fractal_net.py 关键输出三方一致；ReservoirPy v0.4.3 克隆并验证 API；MuJoCo 3.6.0 安装。
- **M1 进行中**：MIC 修复验证（三角格键稀释曲线爬升慢，sample 数待调）、单边约束力学求解器、MuJoCo 最小索网算例（`scripts/mujoco_minimal_cable_net.py` 骨架已写）。
- **储备池对接**：已锁定主流开源项目 **ReservoirPy v0.4.3**（github.com/reservoirpy/reservoirpy）。材料中未指明具体仓库，ReservoirPy 是 WebSearch 确认的最成熟 ESN 实现。核心 API：`Reservoir`（Node 子类）→ `Ridge`（离线岭回归）→ `Model`（训练/推理管道）。对接缺口：真实物理张力/位移时间序列喂入 ReservoirPy states 接口。

### 第二层（通用生成机制）

- **十个算子定义完成**（operators.md），全部为 `empty_shell`：抽象 / 降维 / 升维 / 递归 / 耦合 / 对偶 / 拓扑 / 涌现 / 进化 / 证伪
- **算子 递归**：Lab `geometry.py` 的 `iter_rings` + `max_rings=100_000` 防护（代码已有，定义已填）
- **算子 拓扑**：DOCX experiment_c 用 `cycle_rank = E − N + C`（图论）代替曲面 b₁，面积低估 19%（已人工发现，无自动检查）
- **算子 证伪**：方格天然临界被 Ellenbroek & Mao 2011 证伪；MIC 缺失导致三角格子键稀释曲线归零（均为人工发现）

### 第三层（范式生成系统）

**完全未实现**。无自动生成、无自动反例搜索、无机器可查询的知识图谱、无范式迭代循环。

## 外部开源依赖

| 项目 | 版本 | 仓库 | 克隆原因 |
|------|------|------|---------|
| **ReservoirPy** | v0.4.3 | github.com/reservoirpy/reservoirpy | 最成熟的开源 ESN 实现（Python + JAX 双语义，v0.4.0 2025-08 重大更新）。材料中未指明具体储备池仓库，按 WebSearch 主流选此项目 |
| **MuJoCo** | 3.6.0 | mujoco.org | 物理仿真（索网、接触、动力学），Python 3.13 wheel 直接可装 |
| **gmsh** | 4.15.2 | gmsh.info | 网格生成，pip 可用但缺失系统 libGLU.so.1（需 root 权限）|

**待克隆的候选**（WebSearch 发现，材料未引用）：
- [OpenPRC](https://arxiv.org/abs/2604.07423) — 2026 arXiv 物理储备池统一评估框架（schema-driven pipeline）
- [OpenReservoirComputing (ORC)](https://arxiv.org/abs/2603.14802) — 2026 arXiv JAX / Equinox 储备池

**账号下未找到相关仓库**：YIMENGLAOSHI 账号现有 109 个仓库，grep "reserv\|cdsi\|net\|cable\|fract\|phys\|mesh\|elastic" 无匹配。「克隆账号下相关仓库」任务输出：**0 个**。

## 快速开始

```bash
# Lab 原型（纯 NumPy）
cd CDSI
pip install -e ".[dev]"           # 或 python3 -m venv .venv && .venv/bin/pip install -e ".[dev]"
python -m pytest -q               # 9 passed
PYTHONPATH=. python examples/run_demo.py

# verify_fractal_net.py 复算（纯 NumPy）
python scripts/verify_fractal_net.py

# ReservoirPy 储备池（需单独 venv）
python3 -m venv .venv-rp && .venv-rp/bin/pip install reservoirpy
.venv-rp/bin/python -c "from reservoirpy.nodes import Reservoir, Ridge; from reservoirpy.model import Model; print('OK')"

# MuJoCo 最小索网（需单独 venv）
python3 -m venv .venv-sim && .venv-sim/bin/pip install mujoco==3.6.0 numpy
.venv-sim/bin/python scripts/mujoco_minimal_cable_net.py
```

## 安全边界

此代码不用于火箭捕获、载人系统、飞行器或其他安全关键装置控制。任何实物捕获试验须先经过独立机械设计审查、载荷工况分析、失效安全设计和专业实验室验证（Lab README 原文）。

## 仓库元信息

- **Owner**：YIMENGLAOSHI
- **可见性**：Private
- **首次创建**：2026-12-20
- **材料来源**：四份附件（见 docs/CODE_INVENTORY.md）
- **Token 使用约定**：GITHUB_TOKEN 只通过 export 传入环境变量，不写入 .env.local（已 .gitignore）、.git/config 或任何文件
