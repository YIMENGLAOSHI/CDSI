# 06 Verification & Evolution — 占位

## 本部分负责

形式验证、反例搜索、实验复现、模型修正、版本演进。

## 当前状态

**partial** — 已有：
- 手工验证记录：`docs/CRITICAL_CONCLUSIONS.md` 中的 A 类已验证结论、B 类已证伪冲突
- `scripts/verify_fractal_net.py` — 自动数值复算脚本（MIC 修复后关键输出与三方材料一致）
- Lab 原型的 9 个单元测试（geometry / mechanics / observability / reservoir）
- HTML 蓝图的**风险矩阵与止损线**（已整合进 ROADMAP.md 各阶段）

**完全未实现**：
- 形式验证（拓扑 b₁ 的自动化数学检查）
- 自动反例搜索（参数空间中寻找 GNN rollout 发散点、逆设计候选的物理失效点）
- 实验复现框架（自动生成实验协议 → 接收 DIC/FBG 数据 → 自动对账）
- 模型自动修正（当储备池 readout 漂移时自动再训练）
- 版本演进记录（EvolutionLog 的自动生成）

## 反例搜索的示例（当前人工）

| 问题 | 反例 | 状态 |
|------|------|------|
| 方格 z=4 天然临界 | Ellenbroek & Mao 2011：方格有亚广延软模 | 已证伪 |
| 打结 → b₁=3 | DOCX 复核：单 1-handle 连两边界 b₁=2 | 已证伪（降级为设计选项）|
| verify_fractal_net.py 三角格子键稀释曲线归零 | HTML 发现缺失 MIC，修复后复现正常曲线 | 已修复 |
| cycle_rank ≡ b₁ | DOCX experiment_c 用 cycle_rank，面积低估 19% | 已发现但未修复 |
| 单边约束缺失（负张力） | HTML 实测 7.55% 键步处于非物理态 | Lab 已加 tension_only |

## 需要实现

- VerificationRecord 的自动生成（从仿真 / 实验结果 → 验证记录）
- EvolutionLog 的版本管理（每次范式迭代自动记录：哪些假设被证伪、哪些被保留）
- 反例搜索框架（贝叶斯优化 / 参数扫描，系统发现模型失效区）
- 形式化 b₁ 验证（基于 Euler 示性数 / Pebble Game，自动验算编织拓扑）

## 关联文档

- `docs/CRITICAL_CONCLUSIONS.md` B 类材料间冲突（本质是已发现的反例）
- `docs/operators.md` 算子 10「证伪」
- `docs/schemas.md` VerificationRecord / EvolutionLog schema
- `docs/ROADMAP.md` 各阶段止损线
