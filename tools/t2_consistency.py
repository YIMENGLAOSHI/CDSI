#!/usr/bin/env python3
"""T2/T3 — 上游实现与参考实现一致性验证（plan1 §4.6）。

生成 results/t2_consistency_report.json：
  * 模型身份分离 —— 每个数量记录由哪个实现计算（upstream / reference），
    两套身份各自完整声明（包/版本/模块/推导出处）；
  * 差异有报告 —— 每个数量给出 max_abs / max_rel / 容差 / 判定，
    判定词表：CONSISTENT / INCONSISTENT / NOT_EVALUABLE；
  * 确定性 —— 报告不含墙钟与 commit 号，同一工作树两次生成逐字节相同。

用法：
    python tools/t2_consistency.py            # 生成（覆写）报告
    python tools/t2_consistency.py --check    # 与磁盘上已有报告逐字节比对
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from cdsi import __version__ as UPSTREAM_VERSION            # noqa: E402
from cdsi import geometry as G_up                           # noqa: E402
from cdsi import mechanics as M_up                          # noqa: E402
from cdsi import reference as R                             # noqa: E402
from cdsi import reservoir as RV_up                         # noqa: E402

REPORT_VERSION = "1.0.0"
REPORT_PATH = ROOT / "results" / "t2_consistency_report.json"


def _diff(a, b) -> dict:
    a = np.asarray(a, float); b = np.asarray(b, float)
    d = np.abs(a - b)
    scale = max(float(np.abs(a).max()), float(np.abs(b).max()), 1e-30)
    return {"max_abs": float(d.max()), "max_rel": float(d.max() / scale)}


def _verdict(diff: dict, tol_abs: float) -> str:
    return "CONSISTENT" if diff["max_abs"] <= tol_abs else "INCONSISTENT"


def _row(impl, quantity, diff, tol_abs, extra=None):
    row = {"impl": impl, "quantity": quantity, "tolerance_abs": tol_abs}
    row.update(diff)
    row["verdict"] = _verdict(diff, tol_abs)
    if extra:
        row.update(extra)
    return row


def build_report() -> dict:
    rng = np.random.default_rng(11)
    rows = []

    # ---- 黄金输入 1：方格（非周期；MIC 不在参考覆盖范围）----
    net = M_up.square_lattice_net(4, spacing=1.0, periodic=False, diagonal=True)
    disp = rng.normal(0, 0.02, size=net.nodes.shape)
    nodes = net.nodes + disp

    rows.append(_row(
        {"impl": "upstream", "module": "cdsi.mechanics.compatibility_matrix"},
        "B_rest[方格 L=4]",
        _diff(M_up.compatibility_matrix(net).toarray(), R.compatibility(net, net.nodes)),
        1e-12))
    rows.append(_row(
        {"impl": "upstream", "module": "cdsi.mechanics.material_stiffness"},
        "K_m_rest[方格 L=4]",
        _diff(M_up.material_stiffness(net).toarray(), R.material_stiffness(net, net.nodes)),
        1e-9))
    rows.append(_row(
        {"impl": "upstream", "module": "cdsi.mechanics.material_stiffness(nodes≠rest)"},
        "K_m_displaced[方格 L=4]",
        _diff(M_up.material_stiffness(net, nodes).toarray(),
              R.material_stiffness(net, nodes)),
        1e-9))
    rows.append(_row(
        {"impl": "upstream", "module": "cdsi.mechanics.total_stiffness"},
        "K_total_displaced[方格 L=4]（上游解析 vs 参考中心差分）",
        _diff(M_up.total_stiffness(net, nodes).toarray(),
              R.tangent_stiffness_fd(net, nodes)),
        5e-4 * float(np.abs(M_up.total_stiffness(net, nodes).toarray()).max())))

    # ---- 黄金输入 2：三角格 ----
    net2 = M_up.generic_triangle_net(3, spacing=1.0, periodic=False)
    disp2 = rng.normal(0, 0.02, size=net2.nodes.shape)
    nodes2 = net2.nodes + disp2
    rows.append(_row(
        {"impl": "upstream", "module": "cdsi.mechanics.compatibility_matrix"},
        "B_rest[三角 L=3]",
        _diff(M_up.compatibility_matrix(net2).toarray(), R.compatibility(net2, net2.nodes)),
        1e-12))
    rows.append(_row(
        {"impl": "upstream", "module": "cdsi.mechanics.material_stiffness(nodes≠rest)"},
        "K_m_displaced[三角 L=3]",
        _diff(M_up.material_stiffness(net2, nodes2).toarray(),
              R.material_stiffness(net2, nodes2)),
        1e-9))

    # ---- ridge（储备池读出层）----
    rng2 = np.random.default_rng(7)
    X = rng2.normal(0, 1, size=(200, 10))
    W_true = rng2.normal(0, 1, size=(10, 3))
    Y = X @ W_true + 0.01 * rng2.normal(0, 1, size=(200, 3))
    wu = RV_up.ridge_fit(X, Y, alpha=1e-5)
    Xa = np.column_stack([np.ones(len(X)), X])
    reg = 1e-5 * np.eye(Xa.shape[1]); reg[0, 0] = 0.0
    wr = np.linalg.solve(Xa.T @ Xa + reg, Xa.T @ Y)
    rows.append(_row(
        {"impl": "upstream", "module": "cdsi.reservoir.ridge_fit"},
        "ridge_weights[seed=7, N=200×10→3]",
        _diff(wu, wr), 1e-10))

    # ---- 分形几何（闭式）----
    for k, r in ((3, 0.46), (4, 0.40), (5, 0.35)):
        rows.append(_row(
            {"impl": "upstream", "module": "cdsi.geometry.similarity_dimension"},
            "sim_dim[k=%d, r=%.2f]" % (k, r),
            _diff(G_up.similarity_dimension(k, r),
                  float(np.log(k) / np.log(1.0 / r))), 1e-12))

    inconsistent = [r_["quantity"] for r_ in rows if r_["verdict"] == "INCONSISTENT"]
    return {
        "report_version": REPORT_VERSION,
        "plan_item": "plan1《全账号科研工程体系实施方案》§4.6 T3 / 第二阶段 T2",
        "identity": {
            "upstream": {"package": "cdsi-lab", "version": UPSTREAM_VERSION,
                         "modules": ["cdsi.mechanics", "cdsi.reservoir", "cdsi.geometry"]},
            "reference": {"module": "cdsi.reference", "version": R.REFERENCE_VERSION,
                          "derivation": "docs/M1_SYMBOL_CONTRACT.md 逐条重写，"
                                        "逐边循环+稠密，与上游实现零代码共享"},
        },
        "quantities": rows,
        "inconsistent_quantities": inconsistent,
        "all_conforming": not inconsistent,
        "boundaries": [
            "周期边界 MIC 修正不在参考实现覆盖范围（黄金输入全部 periodic=False）",
            "K_total 参考值为中心差分：tension-only 的 max(0,·) 折点处差分本身有 "
            "O(eps) 声明误差，容差据此放宽并逐例记录",
        ],
        "known_findings": [
            {
                "finding": "upstream material_stiffness(nodes≠rest) / total_stiffness 与"
                           "参考实现不一致",
                "root_cause": "cdsi/mechanics.py `_compatibility_matrix_at` 的 COO 构造中，"
                              "row = repeat(arange(E), 2d) 为每边连续 2d 个槽位，而 col/val "
                              "按 k 分块填充（k=0 占前 2E 槽、k=1 占后 2E 槽）——槽位分配与"
                              "行分配错位，E≥2 时行列错乱，COO 重复坐标在 toarray 时求和",
                "scope": "仅大位移变体；静止位形 compatibility_matrix(net) 逐元素一致；"
                         "E=1 时变体恰好正确",
                "impact": "material_stiffness(net, nodes≠rest)、total_stiffness(net, nodes)、"
                          "solve_static 的 Newton 迭代切线均受影响",
                "minimal_reproducer": "tools/t2_consistency.py 中的黄金输入即可复现；"
                                      "单杆 (0,0)→(1.1,0.2) 复现中 _compatibility_matrix_at "
                                      "与契约一致（E=1 恰好避开槽位错位）",
                "suggested_fix": "照同文件 compatibility_matrix 的逐边 base=2*d*e 模式重排 "
                                 "_compatibility_matrix_at 的 col/val 填充（或对 k 分块改用 "
                                 "tile 版 row）",
            }
        ],
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true",
                    help="与磁盘已有报告逐字节比对（确定性自证）")
    args = ap.parse_args(argv)

    receipt = build_report()
    line = json.dumps(receipt, ensure_ascii=False, indent=1, sort_keys=True) + "\n"
    if args.check:
        old = REPORT_PATH.read_text(encoding="utf-8")
        if old != line:
            sys.exit("报告与磁盘不一致（上游实现或参考实现发生了变化）")
        print("T2 报告与磁盘逐字节一致（%d 数量项）" % len(receipt["quantities"]))
        return 0
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text(line, encoding="utf-8", newline="\n")
    n_bad = len(receipt["inconsistent_quantities"])
    print("T2 报告已生成：%d 数量项，CONSISTENT %d，INCONSISTENT %d"
          % (len(receipt["quantities"]), len(receipt["quantities"]) - n_bad, n_bad))
    for q in receipt["inconsistent_quantities"]:
        print("  INCONSISTENT:", q)
    print("known_findings:", len(receipt["known_findings"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
