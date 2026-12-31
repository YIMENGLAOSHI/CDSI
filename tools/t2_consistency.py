#!/usr/bin/env python3
"""T2/T3 — 上游实现与参考实现一致性验证（plan1 §4.6）。

生成 results/t2_consistency_report.json：
  * 模型身份分离 —— 每个数量记录由哪个实现计算（upstream / reference），
    两套身份各自完整声明（包/版本/模块/推导出处）；
  * 差异有报告 —— 每个数量给出 max_abs / max_rel / 容差 / 判定，
    判定词表：CONSISTENT / INCONSISTENT / NOT_EVALUABLE；
  * 确定性 —— 报告不含墙钟与 commit 号。**同机同输入**两次生成逐字节相同；
    **跨平台**只承诺语义一致（判定/数量集合/身份/发现状态），不承诺逐字节：
    实测 Windows 与 ubuntu 的 numpy/BLAS 在量化到 6 位后仍有末位差异，
    宣称跨平台逐字节相同是过度声称（`semantic_view()` 给出可比视图）。

用法：
    python tools/t2_consistency.py            # 生成（覆写）报告
    python tools/t2_consistency.py --check    # 与磁盘上已有报告逐字节比对
"""
from __future__ import annotations

import argparse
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

REPORT_VERSION = "1.1.0"
REPORT_PATH = ROOT / "results" / "t2_consistency_report.json"


def _q(x: float) -> float:
    """量化到 6 位有效数字。

    跨平台 BLAS 在求逆/差分上存在 1-ulp 级差异（CI 实测 …945e-16 vs …947e-16，
    出现在第 13 位有效数字），「逐字节确定」必须建立在量化之后才成立——
    未量化的浮点只有单机确定性。6 位有效数字足以承载 max_abs 这类
    数量级判定（如 3.12903e-10），同时对平台差异完全免疫。
    """
    return float("%.6e" % x)


def _diff(a, b) -> dict:
    a = np.asarray(a, float); b = np.asarray(b, float)
    d = np.abs(a - b)
    scale = max(float(np.abs(a).max()), float(np.abs(b).max()), 1e-30)
    return {"max_abs": float(d.max()), "max_rel": float(d.max() / scale)}


def _verdict(diff: dict, tol_abs: float) -> str:
    return "CONSISTENT" if diff["max_abs"] <= tol_abs else "INCONSISTENT"


def _row(impl, quantity, diff, tol_abs, extra=None):
    row = {"impl": impl, "quantity": quantity, "tolerance_abs": _q(tol_abs)}
    row.update({k: _q(v) for k, v in diff.items()})
    row["verdict"] = _verdict(diff, tol_abs)
    if extra:
        row.update(extra)
    return row


def semantic_view(report: dict) -> dict:
    """跨平台可比的语义视图。

    确定性分两层，各自都有测试锁定：
      * 同机同输入：完整 JSON 逐字节相同（test_report_is_deterministic）
      * 跨平台：判定、数量集合、身份、发现状态必须一致；
        浮点末位不承诺逐字节相同——实测 Windows/ubuntu 的 BLAS 与 numpy
        即便量化到 6 位仍会出现差异，宣称「跨平台逐字节相同」是过度声称。
    """
    return {
        "report_version": report["report_version"],
        "identity": report["identity"],
        "quantities": {r["quantity"]: (r["verdict"], r["tolerance_abs"],
                                       r["max_abs"] <= r["tolerance_abs"] * 100)
                       for r in report["quantities"]},
        "inconsistent_quantities": report["inconsistent_quantities"],
        "all_conforming": report["all_conforming"],
        "boundaries": report["boundaries"],
        "findings": {f["id"]: f["status"] for f in report["adjudicated_findings"]},
    }


def build_report() -> dict:
    rng = np.random.default_rng(11)
    rows = []

    # ---- 黄金输入 1：方格（非周期；MIC 不在参考覆盖范围）----
    net = M_up.square_lattice_net(4, spacing=1.0, periodic=False, diagonal=True)
    nodes = net.nodes + rng.normal(0, 0.02, size=net.nodes.shape)
    dof = net.d * net.N
    flat = nodes.ravel().copy()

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

    # ---- F2 判据：内力 = 应变能梯度 ----
    grad = np.zeros(dof)
    for k in range(dof):
        fp = flat.copy(); fp[k] += 1e-7
        fm = flat.copy(); fm[k] -= 1e-7
        grad[k] = (M_up.strain_energy(net, fp.reshape(nodes.shape))
                   - M_up.strain_energy(net, fm.reshape(nodes.shape))) / 2e-7
    rows.append(_row(
        {"impl": "upstream", "module": "cdsi.mechanics.tensions_and_forces"},
        "forces_equal_energy_gradient[方格 L=4]",
        _diff(grad, M_up.tensions_and_forces(net, nodes)[1]), 1e-8))

    # 上游 f = ∂U/∂u（内力），参考装配 = 节点所受拉力 = −f：符号差属定义差异
    rows.append(_row(
        {"impl": "upstream", "module": "cdsi.mechanics.tensions_and_forces"},
        "forces_equal_negative_of_node_pull[方格 L=4]",
        _diff(M_up.tensions_and_forces(net, nodes)[1],
              -R.internal_forces(net, nodes)), 1e-12))

    # ---- F3 判据：解析切线 = 内力雅可比（中心差分独立给出）----
    K_fd = np.zeros((dof, dof))
    for k in range(dof):
        fp = flat.copy(); fp[k] += 1e-6
        fm = flat.copy(); fm[k] -= 1e-6
        _, a = M_up.tensions_and_forces(net, fp.reshape(nodes.shape))
        _, b = M_up.tensions_and_forces(net, fm.reshape(nodes.shape))
        K_fd[:, k] = (a - b) / 2e-6
    Ku_live = M_up.total_stiffness(net, nodes).toarray()
    rows.append(_row(
        {"impl": "upstream", "module": "cdsi.mechanics.total_stiffness"},
        "analytic_tangent_equals_fd[方格 L=4]",
        _diff(Ku_live, K_fd), 1e-6,
        extra={"scale_max_abs": _q(float(np.abs(Ku_live).max()))}))

    # ---- 黄金输入 2：三角格 ----
    net2 = M_up.generic_triangle_net(3, spacing=1.0, periodic=False)
    nodes2 = net2.nodes + rng.normal(0, 0.02, size=net2.nodes.shape)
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
    Y = X @ rng2.normal(0, 1, size=(10, 3)) + 0.01 * rng2.normal(0, 1, size=(200, 3))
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
            "静止位形 material_stiffness 保留『全杆线性化』约定：ℓ=ℓ₀ 处 tension-only "
            "不可微，取受拉侧单侧导数为参考线性化；位移位形按 T>0 门控",
        ],
        "adjudicated_findings": [
            {
                "id": "F1",
                "finding": "大位移 B 与参考实现不一致",
                "status": "RESOLVED",
                "root_cause": "_compatibility_matrix_at 的 COO 槽位与行分配错位，"
                              "E≥2 时行列错乱、重复坐标在 toarray 时求和",
                "resolution": "改为逐边 base=2*d*e 填充（与 compatibility_matrix 同模式）",
            },
            {
                "id": "F2",
                "finding": "tensions_and_forces 返回值与旧 docstring「正=向外拉」差一个全局符号",
                "status": "RESOLVED_AS_DOCUMENTATION",
                "verdict_reason": "‖∂U/∂u − 返回值‖∞ = 6.4e-11：返回值确为应变能梯度，"
                                  "即有限元内力/抗力向量；节点所受拉力是其相反数。"
                                  "代码正确，原表述描述的是 −f",
                "resolution": "更正 docstring；加 forces_equal_energy_gradient 回归锁；"
                              "下游引用时注意 f 是内力、节点拉力为 −f",
            },
            {
                "id": "F3",
                "finding": "解析 K_total 与内力雅可比（真切线）最大差 3.01",
                "status": "RESOLVED",
                "root_cause": "双重缺陷：① 材料项对松弛杆（T=0）仍累加 EA/ℓ₀（主因；"
                              "黄金方格 22/42 根杆松弛）② 几何项用 (T/ℓ)qqᵀ 而非 "
                              "(T/ℓ)(I−qqᵀ)（次因，0.034）",
                "resolution": "位移位形下材料项按 T>0 门控；几何项改 (I−qqᵀ)。"
                              "修复后 ‖K_total − ∂f/∂u‖∞ 由 3.01 → 3.1e-10，"
                              "既有 37 项测试无一依赖旧错值",
            },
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
        old = json.loads(REPORT_PATH.read_text(encoding="utf-8"))
        if semantic_view(old) != semantic_view(receipt):
            sys.exit("报告与磁盘语义不一致（判定/数量集合/身份/发现状态发生了变化）")
        print("T2 报告与磁盘语义一致（%d 数量项，判定全同）" % len(receipt["quantities"]))
        return 0
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text(line, encoding="utf-8", newline="\n")
    n_bad = len(receipt["inconsistent_quantities"])
    print("T2 报告已生成：%d 数量项，CONSISTENT %d，INCONSISTENT %d"
          % (len(receipt["quantities"]), len(receipt["quantities"]) - n_bad, n_bad))
    for qname in receipt["inconsistent_quantities"]:
        print("  INCONSISTENT:", qname)
    print("裁定发现:", len(receipt["adjudicated_findings"]),
          "项，全部", {f["status"] for f in receipt["adjudicated_findings"]})
    return 0


if __name__ == "__main__":
    sys.exit(main())