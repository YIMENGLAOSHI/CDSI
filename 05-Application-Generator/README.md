# 05 Application Generator — 占位

## 本部分负责

将已验证的方法 / 理论 / 模型组合成可交付的应用模板。

## 当前状态

**empty_shell** — 尚无任何 ApplicationTemplate 定义。

CHARTER 声明的**优先应用**（来自 Lab README / HTML 蓝图共识）：
1. 冲击 / 振动事件分类
2. 结构健康监测
3. 软体机器人触觉预处理
4. 自适应超材料

**远期独立工程分支**（不作为首个验证场景，必须经过独立安全审查）：
- 航天在轨碎片捕获网 / 火箭回收
- 实时临界储备池（HTML 明确：近临界 15 m 索网 100 N 时 497 ms >> 160 ms 预算，实时不可行）

## 安全关键声明

任何涉及**载人、飞行、火箭、航天器、医疗**的应用，必须：
1. 标注 risk_level=critical
2. 有独立于 CDSI 的安全审查记录
3. 有失效安全设计、载荷工况分析、专业实验室验证
4. 不将 CDSI 的研究原型结论直接用于控制代码

## 需要实现

- ApplicationTemplate 的定义系统（基于 schemas.md）
- 应用生成时的安全过滤（risk_level 检查）
- 交付物的 V&V 证据链生成

## 关联文档

- `docs/CHARTER.md` 组织结构第 05 部分
- `docs/schemas.md` ApplicationTemplate schema
- `docs/ROADMAP.md` M5 阶段
