#!/usr/bin/env python3
"""TOE 接口对接生成器：命题候选表 + 十算子 × 接口 × 可观测量格点。

输入：data/toe_bridge_candidates.json（唯一事实源）
输出：
  docs/toe_bridge_candidates.md
  docs/toe_bridge_grid.md
  data/toe_bridge_grid.csv

用法：
  python scripts/toe_bridge_grid.py          # 生成
  python scripts/toe_bridge_grid.py --check  # 只校验，不写文件

仅依赖标准库。生成结果确定，可重复运行。
"""
from __future__ import annotations

import csv
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "data" / "toe_bridge_candidates.json"
OUT_CANDIDATES = ROOT / "docs" / "toe_bridge_candidates.md"
OUT_GRID = ROOT / "docs" / "toe_bridge_grid.md"
OUT_CSV = ROOT / "data" / "toe_bridge_grid.csv"

GRADES = {"A", "B", "C", "D"}
COMPARISON = {"重合", "部分重合", "分歧", "无对照"}
REQUIRED_TEXT = ["object", "statement", "literature_delta", "criterion", "computation", "if_refuted"]
ACTIVE_INTERFACES = ["IF1", "IF2", "IF3"]


def load() -> dict:
    with SRC.open(encoding="utf-8") as f:
        return json.load(f)


def validate(data: dict) -> list[str]:
    errors: list[str] = []
    iface_codes = {i["code"] for i in data["interfaces"]}
    op_codes = {o["code"] for o in data["operators"]}
    obs_codes = {o["code"] for o in data["observables"]}
    seen = set()
    for c in data["candidates"]:
        cid = c.get("id", "<无 id>")
        if cid in seen:
            errors.append(f"{cid}: id 重复")
        seen.add(cid)
        if c.get("interface") not in iface_codes:
            errors.append(f"{cid}: interface 非法")
        if c.get("grade") not in GRADES:
            errors.append(f"{cid}: grade 非法")
        if c.get("comparison", {}).get("status") not in COMPARISON:
            errors.append(f"{cid}: comparison.status 非法")
        for key in REQUIRED_TEXT:
            if not str(c.get(key, "")).strip():
                errors.append(f"{cid}: 缺字段 {key}")
        if not c.get("source"):
            errors.append(f"{cid}: 缺来源锚点")
        for s in c.get("source", []):
            if not s.get("path") or not s.get("line"):
                errors.append(f"{cid}: 来源锚点缺 path/line")
        for op in c.get("operators", []):
            if op not in op_codes:
                errors.append(f"{cid}: 未知算子 {op}")
        for ob in c.get("observables", []):
            if ob not in obs_codes:
                errors.append(f"{cid}: 未知可观测量 {ob}")
        if c.get("interface") in ACTIVE_INTERFACES and not (c.get("operators") and c.get("observables")):
            errors.append(f"{cid}: 活动接口命题必须声明算子与可观测量")
    return errors


def coverage(data: dict) -> dict[tuple[str, str, str], list[str]]:
    cov: dict[tuple[str, str, str], list[str]] = {}
    for c in data["candidates"]:
        if c["interface"] not in ACTIVE_INTERFACES:
            continue
        for op in c.get("operators", []):
            for ob in c.get("observables", []):
                cov.setdefault((c["interface"], op, ob), []).append(c["id"])
    return cov


def cell_status(adm: dict, iface: str, op: str, ob: str, cov: dict) -> tuple[str, str]:
    op_ok = op in adm[iface]["operators"]
    ob_ok = ob in adm[iface]["observables"]
    if not op_ok and not ob_ok:
        return "空格", "R1+R2"
    if not op_ok:
        return "空格", "R1"
    if not ob_ok:
        return "空格", "R2"
    if (iface, op, ob) in cov:
        return "可执行", "—"
    return "有条件", "R3"


def build_rows(data: dict) -> list[dict]:
    adm = data["admissibility"]
    cov = coverage(data)
    rows = []
    for iface in ACTIVE_INTERFACES:
        for op in data["operators"]:
            for ob in data["observables"]:
                status, reason = cell_status(adm, iface, op["code"], ob["code"], cov)
                rows.append({
                    "interface": iface,
                    "operator": op["code"],
                    "operator_name": op["name"],
                    "observable": ob["code"],
                    "observable_name": ob["name"],
                    "status": status,
                    "reason": reason,
                    "candidates": "/".join(cov.get((iface, op["code"], ob["code"]), [])),
                })
    return rows


def summarize(rows: list[dict]) -> dict:
    out = {}
    for iface in ACTIVE_INTERFACES:
        sub = [r for r in rows if r["interface"] == iface]
        out[iface] = {
            "total": len(sub),
            "可执行": sum(r["status"] == "可执行" for r in sub),
            "有条件": sum(r["status"] == "有条件" for r in sub),
            "空格": sum(r["status"] == "空格" for r in sub),
            "R1": sum(r["reason"] in ("R1", "R1+R2") for r in sub),
            "R2": sum(r["reason"] in ("R2", "R1+R2") for r in sub),
            "R3": sum(r["reason"] == "R3" for r in sub),
        }
    return out


def df_table() -> list[tuple[float, float, float, float, bool]]:
    pairs = [(3, 0.46), (3, 0.4637), (3, 0.5), (2, 0.5), (4, 0.4), (5, 0.3), (3, 0.3)]
    out = []
    for k, r in pairs:
        kr = k * r
        df = math.log(k) / math.log(1 / r)
        out.append((k, r, kr, df, kr < 1))
    return out


def render_candidates(data: dict) -> str:
    lines = [
        "# TOE 接口对接：可证伪命题候选",
        "",
        "> 本文件由 `scripts/toe_bridge_grid.py` 从 `data/toe_bridge_candidates.json` 生成，请勿手改。",
        f"> TOE 仓库基准：`{data['meta']['toe_repo']}` @ `{data['meta']['toe_commit'][:12]}`；"
        f"结论摘要见 [`toe_repo_reading.md`](toe_repo_reading.md)。",
        "",
        "## 0. 说明",
        "",
        "每条命题按六项登记：对象、来源、与文献差别、判据、所需计算、被推翻会怎样。",
        "档位沿用 CDSI 的 A/B/C/D：A 有直接机制、B 需改造、C 只是数学类比、D 不成立或已被反驳。",
        "“独立推演”指此前基于 Theory of Everything 视角的三份材料，逐条对照见 "
        "[`toe_bridge.md`](toe_bridge.md) 的“与独立推演的对照”一节。",
        "",
        "## 1. 候选总表",
        "",
        "| ID | 命题 | 接口 | 档 | 与独立推演 |",
        "|---|---|---|---|---|",
    ]
    iface_name = {i["code"]: i["name"] for i in data["interfaces"]}
    for c in data["candidates"]:
        lines.append(
            f"| {c['id']} | {c['title']} | {c['interface']} {iface_name[c['interface']]} | "
            f"{c['grade']} | {c['comparison']['status']} |"
        )
    lines += ["", "## 2. 逐条登记", ""]
    for c in data["candidates"]:
        lines += [
            f"### {c['id']}　{c['title']}",
            "",
            f"- **接口**：{c['interface']}　{c['interface_def'] if 'interface_def' in c else iface_name[c['interface']]}",
            f"- **档位**：{c['grade']}",
            f"- **对象**：{c['object']}",
            f"- **命题**：{c['statement']}",
            "- **来源**：",
        ]
        for s in c["source"]:
            lines.append(f"  - `{s['path']}`:{s['line']} — {s['note']}")
        lines += [
            f"- **与文献差别**：{c['literature_delta']}",
            f"- **判据**：{c['criterion']}",
            f"- **所需计算**：{c['computation']}",
            f"- **被推翻会怎样**：{c['if_refuted']}",
            f"- **与独立推演对照**：{c['comparison']['status']} — {c['comparison']['note']}",
            "",
        ]
    return "\n".join(lines) + "\n"


def render_grid(data: dict, rows: list[dict], summ: dict) -> str:
    op_name = {o["code"]: o["name"] for o in data["operators"]}
    obs_name = {o["code"]: o["name"] for o in data["observables"]}
    total = len(rows)
    lines = [
        "# TOE 接口对接：十算子 × 接口 × 可观测量 枚举格点",
        "",
        "> 本文件由 `scripts/toe_bridge_grid.py` 生成，可重复运行；机读版见 `data/toe_bridge_grid.csv`。",
        "",
        "## 1. 格点定义",
        "",
        f"- 算子：{len(data['operators'])} 个（" + "、".join(o["name"] for o in data["operators"]) + "）",
        f"- 接口：3 个（IF1/IF2/IF3）",
        f"- 可观测量：{len(data['observables'])} 个（" + "、".join(o["name"] for o in data["observables"]) + "）",
        f"- 总格数：{len(data['operators'])} × 3 × {len(data['observables'])} = **{total}**",
        "",
        "格点状态：`可执行` = 有命题候选覆盖；`有条件` = 允许但当前无候选；`空格` = 算子或可观测量在该接口无定义。",
        "空格原因：R1 算子在该接口无定义；R2 可观测量在该接口无定义；R3 无候选覆盖（方法缺口）。",
        "",
        "## 2. 覆盖率",
        "",
        "| 接口 | 可执行 | 有条件 | 空格 | R1 | R2 | R3 | 合计 |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for iface in ACTIVE_INTERFACES:
        s = summ[iface]
        lines.append(
            f"| {iface} | {s['可执行']} | {s['有条件']} | {s['空格']} | {s['R1']} | {s['R2']} | {s['R3']} | {s['total']} |"
        )
    lines += [
        "",
        "覆盖率是“候选标签的笛卡尔积”上限：`可执行` 只表示该格有候选可挂靠，不表示已完成计算。",
        "",
        "## 3. 上限清单（允许格）",
        "",
        "每个算子一行，列出该接口下允许的可观测量及覆盖它的候选。"
        "`（R4）` 表示还需要边界自由度或连续极限，见 `toe_bridge.md`。",
        "",
    ]
    adm = data["admissibility"]
    for iface in ACTIVE_INTERFACES:
        lines += [f"### {iface}", "", "| 算子 | 允许的可观测量 | 覆盖候选 |", "|---|---|---|"]
        for op in data["operators"]:
            if op["code"] not in adm[iface]["operators"]:
                continue
            cells = []
            for ob in data["observables"]:
                if ob["code"] not in adm[iface]["observables"]:
                    continue
                ids = [r["candidates"] for r in rows
                       if r["interface"] == iface and r["operator"] == op["code"]
                       and r["observable"] == ob["code"] and r["candidates"]]
                tag = "（R4）" if iface == "IF2" and op["code"] in ("DUAL", "TOPO") else ""
                cells.append(f"{ob['name']}{tag}" + (f"［{'/'.join(ids)}］" if ids else ""))
            lines.append(f"| {op['name']} | {'；'.join(cells)} | {'；'.join(sorted({i for r in rows if r['interface']==iface and r['operator']==op['code'] for i in r['candidates'].split('/') if i})) or '—'} |")
        lines.append("")
    lines += ["## 4. 空格理由统计", ""]
    for iface in ACTIVE_INTERFACES:
        s = summ[iface]
        lines.append(
            f"- **{iface}**：空格 {s['空格']} 格；其中 R1（算子无定义）{s['R1']}、"
            f"R2（可观测量无定义）{s['R2']}；另有 {s['R3']} 格允许但无候选覆盖。"
        )
    lines += [
        "",
        "R1 的典型来源：`升维`、`递归`、`对偶`、`涌现`、`进化` 在 IF1/IF3 中没有可操作定义。",
        "R2 的典型来源：`D_f` 在 IF1 中不是约束量；`τ(T)` 在 IF2 中不是 RG 量；`G(T)` 在 IF2 中不进入不动点分析。",
        "R3 的方法缺口集中在：IF2 的边界自由度与 RT 面对应、IF3 的 τ(T) 对数修正。",
        "",
        "## 5. 数值附录：分形参数与收敛性",
        "",
        "| k | r | k·r | D_f = ln k / ln(1/r) | k·r < 1（总长收敛） |",
        "|---:|---:|---:|---:|---|",
    ]
    for k, r, kr, df, conv in df_table():
        lines.append(f"| {k} | {r} | {kr:.4f} | {df:.4f} | {'是' if conv else '否'} |")
    lines += [
        "",
        "k=3 的非重叠阈值 `r_max = 2√3 − 3 = 0.4641016`；CDSI 采用 `r=0.46`，故 `k·r=1.38>1`，"
        "无限层级总长发散，实物必须截断。该表只复核几何，不构成临界性证据。",
        "",
    ]
    return "\n".join(lines) + "\n"


def main() -> int:
    data = load()
    errors = validate(data)
    if errors:
        print("校验失败：", file=sys.stderr)
        for e in errors:
            print(" -", e, file=sys.stderr)
        return 1
    rows = build_rows(data)
    summ = summarize(rows)
    if "--check" in sys.argv:
        print(f"OK：{len(data['candidates'])} 条候选，{len(rows)} 格，校验通过。")
        return 0
    OUT_CANDIDATES.write_text(render_candidates(data), encoding="utf-8")
    OUT_GRID.write_text(render_grid(data, rows, summ), encoding="utf-8")
    with OUT_CSV.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"已生成：{OUT_CANDIDATES.relative_to(ROOT)}")
    print(f"已生成：{OUT_GRID.relative_to(ROOT)}")
    print(f"已生成：{OUT_CSV.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
