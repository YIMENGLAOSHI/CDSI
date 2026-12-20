# 02 Scientific Knowledge Graph — 占位

## 本部分负责

数学结构、理论、假设、论文、实验、反例的统一管理；每条成果标注 provenance 状态：
- proven_theorem（已有数学定理）
- verified_physics（已验证物理规律）
- verified_experiment（已有实验结果）
- project_hypothesis（项目自提假设）
- ai_candidate（AI 生成候选理论）
- falsified（已被证伪的假设）

## 当前状态

**partial** — 已在 `docs/CRITICAL_CONCLUSIONS.md` 中有**手工整理**的关键结论表（A 类已验证 / B 类材料冲突 / C 类需台架 / D 类完全未解），格式接近 KnowledgeGraph 的 schema，但不是机器可查询的图。

已有的手工整理内容可作为 KnowledgeGraph 的初始 seed，包括：
- 9 条 A 类解析可证结论（r_max, len, overflow_n, b₁, χ², CI 保守性, FIM κ 量纲无效, 波速量级）
- 6 处 B 类材料间冲突（方格宿主、临界指数、ERROR_LOG 数字错误、时延不等式缺失、单边约束草稿缺失、材料重复度）
- 10 条 D 类未解问题（T_c/β/ν、b₁=3 编织拓扑、弯曲刚度效应、储备池任务性能、跨天稳定性、传感器同步、MIC 曲线、完整时延预算、GNN rollout、完整力学求解器）

## 需要实现

- KnowledgeNode 的数据库（支持 Provenance 状态、反向引用、版本演进）
- 自动从仿真 / 实验生成 VerificationRecord
- EvolutionLog 追踪被证伪假设的迁移情况

## 禁止假装已实现

不得声称已有自动知识图谱。当前所有「知识」都是人工整理的 Markdown 表格。
