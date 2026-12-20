# CDSI Schema 与类型约束

本文档定义 CDSI 核心数据结构与类型约束，供 01–06 组织结构共享。**当前全部为类型定义，无实现代码**——与 operators.md 配合，保持空壳但约束明确。

```yaml
schemas:

  # ========= 01 Paradigm Core =========
  Paradigm:
    description: "一个生成范式的完整定义"
    fields:
      id: str (uuid)
      name: str
      charter_ref: str  # → docs/CHARTER.md
      generated_at: datetime
      abstraction_level: enum[specific_system | generic_mechanism | paradigm_generator]
      operators: list[OperatorRef]
      status: enum[draft | validated | deprecated]
    operators:
      OperatorRef:
        alias: str  # → docs/operators.md 的 Alias 字段
        params: dict[str, Any]
        input_schema: str
        output_schema: str
        info_loss: dict

  ParadigmTest:
    description: "范式的可证伪测试"
    fields:
      id: str
      hypothesis: str  # 可证伪的命题
      test_method: enum[mathematical | numerical | simulation | physical_experiment]
      pass_criteria: dict
      current_status: enum[not_run | running | passed | failed | inconclusive]
      falsifiable: bool = true

  # ========= 02 Scientific Knowledge Graph =========
  KnowledgeNode:
    description: "知识图谱节点，标注来源与可证伪状态"
    fields:
      id: str
      content_type: enum[theorem | physical_law | experiment_result | hypothesis | ai_candidate | falsified_hypothesis]
      content: str | formula | structured
      provenance:
        status: enum[proven_theorem | verified_physics | verified_experiment | project_hypothesis | ai_candidate | falsified]
        citations: list[str]  # DOI / arXiv / 内部 ref
      attached_paradigm_ids: list[str]
      attached_operator_aliases: list[str]

  # ========= 03 Simulation & Discovery =========
  SimulationTask:
    description: "可复现的仿真任务定义"
    fields:
      id: str
      simulator: enum[mujoco | fenics | custom_python | reservoirpy]
      repo_ref: str  # external/ 下的路径
      entry_point: str  # python 脚本路径
      params: dict[str, Any]
      reproducible: bool  # 是否固定随机种子 + 参数
      results_schema: str
      validated: bool  # 是否通过数值复核 / 实验对账

  # ========= 04 Intelligence Factory =========
  IntelligenceArchitecture:
    description: "智能系统架构定义"
    fields:
      id: str
      kind: enum[gnn | transformer | reservoir | multi_agent | evolutionary | hybrid]
      repo_ref: str
      api_contract: dict  # input_type / output_type / training_required / online_update
      physics_constraints: list[str]  # 必须满足的物理约束
      known_limits: list[str]

  # ========= 05 Application Generator =========
  ApplicationTemplate:
    description: "可生成的应用模板"
    fields:
      id: str
      problem_class: str
      requires:
        paradigms: list[str]
        simulations: list[str]
        intelligence: list[str]
      safety_constraints: list[str]
      risk_level: enum[low | medium | high | critical]
      # 注：critical 级应用（如火箭回收）需独立安全审查，CDSI 不直接交付

  # ========= 06 Verification & Evolution =========
  VerificationRecord:
    description: "验证记录（形式化 / 仿真 / 实验 / 复现）"
    fields:
      id: str
      target: str  # Paradigm.id / SimulationTask.id / KnowledgeNode.id
      method: enum[formal_proof | numerical | simulation | experiment | reproduction]
      result: enum[verified | partially_verified | contradicted | inconclusive]
      evidence_path: str  # → results/ 目录
      reproduced_by: str  # 谁复现的
      reproduced_at: datetime
      notes: str

  EvolutionLog:
    description: "范式演进记录"
    fields:
      from_paradigm: str
      to_paradigm: str
      trigger: str  # 反例 / 新理论 / 新实验
      falsified_hypothesis: str | null
      added_knowledge: list[str]  # KnowledgeNode.id
      date: datetime

type_constraints:
  - 任何 Paradigm 的 content_type 为 "falsified_hypothesis" 时，必须有至少一条 VerificationRecord (result=contradicted)
  - IntelligenceArchitecture 若涉及在线物理系统，physics_constraints 不得为空
  - risk_level=critical 的 ApplicationTemplate 必须有独立于 CDSI 的安全审查记录
  - SimulationTask 若已标记 reproducible=false，不得作为 VerificationRecord 的 evidence
  - 所有 datetime 字段使用 UTC + ISO 8601

versioning:
  current: "0.1.0"  # 骨架版本，schema 可能调整
  compatibility:
    - 向后兼容至 "0.0.0"
    - 破坏性变更需提升 major version
