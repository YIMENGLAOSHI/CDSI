# 04 Intelligence Factory — 占位

## 本部分负责

GNN、Transformer、物理储备池、多智能体、进化计算。

## 当前状态

**partial** — 已有：
- `cdsi.reservoir.LeakyReservoir` — Lab 自带软件储备池代理（纯 NumPy）
- `external/reservoirpy/` — ReservoirPy v0.4.3 成熟 ESN 实现（Node → Ridge → Model）
- DOCX cable-net-ai/experiment_b_reservoir.py — 合成储备池（已知仅为随机 tanh 递归网络，需替换为 ReservoirPy 或真实物理数据）
- DOCX experiment_a_gnn_surrogate.py — GNN 代理训练骨架（已知 physics_loss 仅总长守恒，缺单边约束；需加 LCP 硬投影层）

**完全未实现**：
- 真实物理数据（MuJoCo / 台架）喂入 ReservoirPy 的接口
- GNN 代理 + 单边约束 + LCP 可微投影
- POD/Galerkin 降阶代理
- Transformer 用于张力场预测

## 储备池对接状态

锁定 ReservoirPy v0.4.3（github.com/reservoirpy/reservoirpy），原因：
1. 材料中**未指明**具体储备池项目名称或 GitHub 仓库
2. WebSearch 确认 ReservoirPy 是**最成熟的开源 ESN 实现**（Python + JAX 双语义，v0.4.0 2025-08 重大更新）
3. 核心 API：`Reservoir`（Node 子类，固定内部权重）→ `Ridge`（离线岭回归读出）→ `Model`（完整训练/推理管道）
4. Lab `LeakyReservoir` 可作为 ReservoirPy 的轻量替代，或直接移除改用 ReservoirPy

**对接缺口**：
- ReservoirPy 的 `Reservoir.step(u)` 输入维度为标量或矢量；真实索网张力/位移时间序列是多通道输出（FBG 32 通道 + DIC 64 通道 + IMU 2 通道），需要明确「reservoir state = 真实物理张力场」的映射
- ReservoirPy 当前仅做离线训练；Lab 原型的「readout 跨天漂移补偿」问题（DOCX 指出的致命问题）需要 ReservoirPy 的 online learning 能力验证

## 关联文档

- `docs/CODE_INVENTORY.md` 层级 2 Lab reservoir + 层级 4 外部依赖
- `docs/ROADMAP.md` M2 阶段（储备池评测）
- `CRITICAL_CONCLUSIONS.md` D4/D5 未解问题（近临界任务性能 + 跨天稳定性）
