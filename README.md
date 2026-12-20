# CDSI — Constraint-Driven Self-Organizing Intelligence

柔性索网物理智能研究平台。把**约束驱动的自组织动力学**（分形层级、刚性渗流临界、单边约束）与**物理储备池计算 / GNN 代理 / 逆设计**三类 AI 范式放在同一张桌面上验证，用 MuJoCo / FEniCS 数值仿真 + 最终台架实测的证据链区分「AI 在物理外面跳舞」和「AI 嵌进物理内核」。

## 项目定位

**一句话**：在受约束的非线性物理网络中，通过可调预张力 / 边界条件产生可观测、可重复、具有短期记忆的高维动力学，以低成本读出器（线性 / 浅层）完成时序任务，并与 GNN 代理、MPC 控制和 LLM 任务编排形成闭环。

**不是**：火箭捕获装置控制代码、可工作的物理智能硬件实现。Lab 原型明确标注 *research prototype; not validated physical hardware*。安全关键用途需独立机械设计审查、失效安全设计、专业实验室验证（Lab README 安全边界）。

**差异化**（来自 Lab TECHNICAL_REVIEW / LITERATURE）：物理储备池并非空白领域。潜在差异化方向是**可调预张力的张力单边网络 + 多模态自感知 + 可重复的临界 / 非临界工作点比较 + 结构韧性与任务性能联合评测**。

## 材料来源

本仓库由四份材料**从零夯起**：

| 材料 | 来源 | 性质 |
|------|------|------|
| `CDSI-Lab-0.1.0.zip` | 对话存档演化出的研究原型 | 当前仓库骨架（Python 代码 + 3 份技术文档） |
| `柔性索网数值复核、代码审计与 AI 物理创新蓝图.html` | 基于 Python 3.11 真实执行的数值复核 | 补实 Lab 原型的 5 处隐藏物理缺陷、MIC 缺失、单边约束缺失 |
| `无标题文档.docx` | 手工推演的复核报告 + AI × 索网讨论 | verify_fractal_net.py 核心脚本、实验 A/B/C 方案、一周判定实验 |
| `柔性索网与分形临界结构_完整打包.zip` | fractal_net.py 原始脚本 + ERROR_LOG 手工推演 + 对话存档 | 归档（含已废弃的手工错误） |

三份材料存在冲突（方格 vs generic 三角格宿主、临界指数、单边约束缺失等），已在 `docs/CRITICAL_CONCLUSIONS.md` 逐条标注，**三方一致版本优先**。

## 目录结构

```
CDSI/
├── cdsi/                # 核心研究原型（Lab 迁移）
│   ├── geometry.py        # 分形环层级 + O(1) 解析计数 + max_rings 防护
│   ├── mechanics.py       # 活动边统计代理（非完整求解器）
│   ├── observability.py   # 数值防御型 FIM + 秩/零空间/CRLB 报告
│   ├── reservoir.py       # LeakyReservoir 软件基线
│   └── experiment.py      # 预张力扫描骨架
├── tests/               # Lab 原型的 9 个单元测试
├── examples/            # run_demo.py（geometry + reservoir + sweep）
├── docs/                # 基础文档
│   ├── GLOSSARY.md        # 概念界定与术语表
│   ├── CODE_INVENTORY.md  # 已有成果与代码盘点（4 层来源）
│   ├── CRITICAL_CONCLUSIONS.md # 关键结论、材料冲突、未解问题
│   └── ROADMAP.md         # M0–M5 路线图 + 硬门槛 + 止损线
├── scripts/             # 可复现脚本
│   ├── verify_fractal_net.py        # DOCX 核心数值复算（纯 NumPy）
│   ├── mic_fix_triang_lattice.py    # HTML MIC 缺失修复验证
│   ├── run_lab_tests.sh             # Lab 原型测试
│   └── mujoco_minimal_cable_net.py  # M1 最小 MuJoCo 索网算例
├── external/            # 外部依赖（克隆的开源仓库）
│   ├── reservoirpy/       # v0.4.3 储备池基线（Reservoir + Ridge + Model）
│   ├── legacy/           # fractal_net.py 原始归档
│   └── cable-net-ai/     # DOCX 草稿代码（需补单边约束后使用）
└── pyproject.toml       # Python 包定义
```

## 当前状态

- **M0 完成**：Lab 原型测试 9 passed；verify_fractal_net.py 关键输出三方一致；ReservoirPy v0.4.3 克隆并验证 API；MuJoCo 3.6.0 安装。
- **M1 进行中**：MIC 修复验证、单边约束力学求解器、MuJoCo 最小索网算例（`scripts/mujoco_minimal_cable_net.py`）。
- **储备池对接**：已锁定主流开源项目 **ReservoirPy v0.4.3**（github.com/reservoirpy/reservoirpy）。材料中未指明具体仓库，ReservoirPy 是 WebSearch 确认的最成熟 ESN 实现，v0.4.0 于 2025-08 刚发重大更新（Python + JAX 双语义）。对接方式：在 M2 阶段用 ReservoirPy 的 `Reservoir → Ridge → Model` 替换 Lab 自带的 `LeakyReservoir` 作为软件基线，同时验证真实索网数据喂入 ReservoirPy 是否能产生比随机递归网络更好的 NRMSE / MC。
- **仍缺**：ReservoirPy 与真实 MuJoCo / 台架数据的接口代码、完整力学求解器、b₁=3 的具体编织拓扑、125 通道传感器同步实测。

## 快速开始

```bash
# Lab 原型（纯 NumPy）
cd /workspace/CDSI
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
