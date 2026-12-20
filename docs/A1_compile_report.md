# A1 实测报告：四模块 41 定理的编译与依赖

> 执行日期：2026-12-20
> 对象：`YIMENGLAOSHI/TOE-SYLVA` @ `270b165bfc45adeebfb2626030fdf5793f7aae31`
> 执行位置：`/tmp/toe/repo`（临时目录；CDSI 仓库未写入任何 Lean 文件或缓存）
> 结论：**四个模块全部编译通过，41/41 定理通过；4 条本地 axiom 均未进入任何定理的依赖。**

---

## 1. 环境

| 项 | 值 |
|---|---|
| 操作系统 | Linux x86_64 |
| CPU / 内存 / 磁盘 | 5 vCPU / 9 GB / 1.4 TB 可用 |
| elan | 4.5.0（`36ddaff58`，2026-11-30） |
| Lean | 4.29.0，commit `98dc76e3c0a9b856c9b98726b713fb04fab16740` |
| 工具链声明 | `lean-toolchain` = `leanprover/lean4:v4.29.0` |
| mathlib | `8a178386ffc0f5fef0b77738bb5449d50efeea95`（来自 `lake-manifest.json`） |
| TOE-SYLVA | `270b165bfc45adeebfb2626030fdf5793f7aae31`（shallow fetch 单 commit） |
| mathlib 缓存 | `lake exe cache get` 下载 8,232 个文件；`.lake` 最终 7.5 GB |

依赖版本取自仓库自带的 `lean-toolchain` 与 `lake-manifest.json`，没有手工改版本。

---

## 2. 方法

1. 在 `/tmp` 下 `git init` + `git fetch --depth 1` 指定 commit，再 `checkout FETCH_HEAD`；不克隆全历史。
2. 工程根为 `sylva_formalization/SylvaFormalization/`，含 `lakefile.lean`、`lean-toolchain`、`lake-manifest.json`。
3. `elan toolchain install leanprover/lean4:v4.29.0`；`lake exe cache get` 拉 mathlib 预编译缓存。
4. 对四个模块逐个执行 `lake build <module>`，记录退出码、墙钟时间、日志。
5. 生成 `CheckAxioms.lean`，导入四模块，对 41 个定理逐个 `#print axioms`，用 `lake env lean` 执行。
6. 解析输出，统计依赖集合；检查 4 条本地 axiom 是否出现。

---

## 3. 逐模块结果

模块名按仓库 `lakefile.lean` 的 roots 写法（无包名前缀）：

| 模块 | 定理数 | 通过 | 失败 | 退出码 | 墙钟 | 编译行耗时 | 警告 | 错误 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `SYLVA_ReplicatorCore` | 3 | 3 | 0 | 0 | 91 s | 68 s | 0 | 0 |
| `SYLVA_CHSHCore` | 2 | 2 | 0 | 0 | 79 s | 53 s | 0 | 0 |
| `SYLVA_Causality` | 14 | 14 | 0 | 0 | 81 s | 54 s | 13 | 0 |
| `PhysicalChemistry.ReactionNetwork` | 22 | 22 | 0 | 0 | 67 s | 45 s | 23 | 0 |
| **合计** | **41** | **41** | **0** | — | **318 s** | — | 36 | 0 |

- 前三个模块的构建日志均显示 `[8248/8248]`；`ReactionNetwork` 显示 `[3288/3288]`，说明后者依赖面较小。
- 警告全部为 linter 提示：`unused variable`（22 处）、`unusedTactic` / `'norm_num' tactic does nothing`（8 处）等；**没有 `declaration uses 'sorry'` 警告**。
- 无编译错误，无超时，无 OOM。

---

## 4. 过程偏差（如实记录）

| 现象 | 原因 | 处理 |
|---|---|---|
| 首次 `lake build SylvaFormalization.SYLVA_ReplicatorCore` 失败：`no such file .../SylvaFormalization/SYLVA_ReplicatorCore.lean` | 仓库把源文件放在工程根目录，`lakefile.lean` 的 roots 写作 `SYLVA_ReplicatorCore`，模块名不带包名前缀 | 改用 `lake build SYLVA_ReplicatorCore`，通过；这是调用方式错误，不是代码错误 |
| `/usr/bin/time` 不存在 | 容器精简 | 改用 `date +%s` 记录墙钟 |
| `CheckAxioms.lean` 首次导入 `SylvaFormalization.SYLVA_*` 报 `unknown module prefix` | 同上，模块名无前缀 | 改为 `import SYLVA_ReplicatorCore` 等，通过 |
| `lake exe cache get` 首次在 600 s 工具超时内未结束 | 8,232 个缓存文件、约 5 GB 下载 | 转入后台等待至完成，未中断 |

以上四项都不影响“模块是否能编译”的结论；但如果不记录，复现者会在本可避免的地方卡住。

---

## 5. 41 个定理的依赖判定

`#print axioms` 对 41 个定理全部返回（无超时、无未知名字）。依赖集合只有两种：

| 依赖集合 | 定理数 | 说明 |
|---|---:|---|
| `propext, Classical.choice, Quot.sound` | 40 | Lean/mathlib 的三条标准公理 |
| `propext, Quot.sound` | 1 | `Sylva.SYLVASCausality.cyclic_causal_model_failure`，不需要选择公理 |

**4 条本地 axiom 的出现次数：**

| 本地 axiom | 声明位置 | 在 41 条依赖中出现次数 | 判定 |
|---|---|---:|---|
| `causal_precedence_transitive_axiom` | `SYLVA_Causality.lean:148` | 0 | 未进入依赖 |
| `arrow_of_time_from_past_hypothesis_axiom` | `SYLVA_Causality.lean:270` | 0 | 未进入依赖 |
| `deficiency_zero_theorem` | `PhysicalChemistry/ReactionNetwork.lean:406` | 0 | 未进入依赖 |
| `thermodynamic_emergence` | `PhysicalChemistry/ReactionNetwork.lean:470` | 0 | 未进入依赖 |

判定依据：对 `/tmp/toe/axioms.log` 做精确名字匹配，四条名字均 0 命中；41 条输出中没有除上述标准公理之外的任何条目。

**结论：** 在这个 commit 与这套工具链下，41 条定理的证明不依赖那 4 条本地 axiom；它们只是声明，未承载这 41 条结论。

---

## 6. 对 A1 猜想的判定

A1 猜想要求：固定版本后 41/41 编译，且 4 条本地 axiom 不进入依赖。

- 编译：**41/41 通过**（4/4 模块，退出码 0）。
- 依赖：**0 次本地 axiom 命中**。
- 因此 A1 在 `270b165` + Lean 4.29.0 + mathlib `8a17838` 下**成立**。

边界必须写清：

1. 本文只证明“能编译、依赖干净”，不证明 41 条定理的**物理陈述**正确。
2. 结论绑定到上述 commit 与版本；换 mathlib commit 可能改变结果，未测试。
3. 只覆盖四个模块的 41 条，不外推到全库 22,453 个文件（那是 A3 的对象）。
4. 未运行 `#print axioms` 之外的语义检查；定理是否“有意义”不在本文范围。

---

## 7. 复现命令

```bash
# 1. 工具链
curl -sSfL https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh | sh -s -- -y --default-toolchain none
export PATH="$HOME/.elan/bin:$PATH"
elan toolchain install leanprover/lean4:v4.29.0

# 2. 取指定 commit
mkdir -p /tmp/toe && cd /tmp/toe
git init repo && cd repo
git remote add origin https://github.com/YIMENGLAOSHI/TOE-SYLVA.git
git fetch --depth 1 origin 270b165bfc45adeebfb2626030fdf5793f7aae31
git checkout FETCH_HEAD

# 3. 构建
cd sylva_formalization/SylvaFormalization
lake exe cache get
lake build SYLVA_ReplicatorCore
lake build SYLVA_CHSHCore
lake build SYLVA_Causality
lake build PhysicalChemistry.ReactionNetwork

# 4. 依赖检查（CheckAxioms.lean 由 41 条 #print axioms 组成）
lake env lean CheckAxioms.lean
```

---

## 8. 原始日志位置

- 构建日志：`/tmp/toe/build_repl.log`、`build_SYLVA_CHSHCore.log`、`build_SYLVA_Causality.log`、`build_PhysicalChemistry_ReactionNetwork.log`
- 依赖日志：`/tmp/toe/axioms.log`
- 依赖检查源：`/tmp/toe/repo/sylva_formalization/SylvaFormalization/CheckAxioms.lean`

这些文件在临时目录，未提交；报告中的数字均可由上述命令重跑得到。
