"""T2/T3 一致性验证（plan1《全账号科研工程体系实施方案》§4.6）。

四个不可妥协的性质：
1. 参考实现与上游在**所有数量**上一致（F1/F2/F3 裁定并修复后）；
2. F2 的性质被回归锁固定：内力必须等于应变能梯度 ∂U/∂u；
3. F3 的性质被回归锁固定：解析切线必须等于内力雅可比（中心差分独立给出）；
4. harness 有牙：参考实现被替换成错的东西时报告必须翻转。
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from cdsi import mechanics as M_up          # noqa: E402
from cdsi import reference as R             # noqa: E402
from cdsi import reference                  # noqa: E402  (负向注入用同一模块对象)
from tools.t2_consistency import build_report, REPORT_PATH  # noqa: E402


def _golden_square():
    rng = np.random.default_rng(11)
    net = M_up.square_lattice_net(4, spacing=1.0, periodic=False, diagonal=True)
    nodes = net.nodes + rng.normal(0, 0.02, size=net.nodes.shape)
    return net, nodes


def _energy_gradient(net, nodes, eps=1e-7):
    dof = net.d * net.N
    g = np.zeros(dof)
    flat = nodes.ravel().copy()
    for k in range(dof):
        fp = flat.copy(); fp[k] += eps
        fm = flat.copy(); fm[k] -= eps
        g[k] = (M_up.strain_energy(net, fp.reshape(nodes.shape))
                - M_up.strain_energy(net, fm.reshape(nodes.shape))) / (2 * eps)
    return g


def test_all_quantities_consistent():
    """F1/F2/F3 处置后，报告不得再有 INCONSISTENT。"""
    report = build_report()
    assert report["all_conforming"] is True, \
        "出现不一致项（若为有意改动，请同步裁定记录）: %s" % report["inconsistent_quantities"]
    assert report["inconsistent_quantities"] == []


def test_f1_displaced_compatibility_locked():
    net, nodes = _golden_square()
    assert np.abs(M_up._compatibility_matrix_at(net, nodes).toarray()
                  - R.compatibility(net, nodes)).max() <= 1e-12


def test_f2_internal_force_is_energy_gradient():
    """F2 回归锁：返回值必须是 ∂U/∂u（节点拉力为其相反数）。"""
    net, nodes = _golden_square()
    g = _energy_gradient(net, nodes)
    f = M_up.tensions_and_forces(net, nodes)[1]
    assert np.abs(g - f).max() <= 1e-8, "f 不再等于应变能梯度——符号约定被改动"
    assert np.abs(g + R.internal_forces(net, nodes)).max() <= 1e-8, \
        "参考装配不再是 −f"


def test_f3_analytic_tangent_matches_fd():
    """F3 回归锁：K_total 必须等于内力雅可比（中心差分独立给出）。

    若有人把材料项恢复成全杆累加、或几何项改回 qqᵀ，本测试与报告同时变红。
    """
    net, nodes = _golden_square()
    dof = net.d * net.N
    K = np.zeros((dof, dof))
    flat = nodes.ravel().copy()
    eps = 1e-6
    for k in range(dof):
        fp = flat.copy(); fp[k] += eps
        fm = flat.copy(); fm[k] -= eps
        _, a = M_up.tensions_and_forces(net, fp.reshape(nodes.shape))
        _, b = M_up.tensions_and_forces(net, fm.reshape(nodes.shape))
        K[:, k] = (a - b) / (2 * eps)
    Ku = M_up.total_stiffness(net, nodes).toarray()
    assert np.abs(Ku - K).max() <= 1e-6, "解析切线偏离内力雅可比（F3 回退）"


def test_slack_bars_carry_no_material_stiffness():
    """F3 ①的物理含义：单根受压杆不得贡献材料刚度。"""
    net = M_up.BarNet(nodes=np.array([[0.0, 0.0], [1.0, 0.0]]),
                      edges=np.array([[0, 1]]),
                      lengths0=np.array([1.0]), EA=np.array([100.0]),
                      tension_only=True, periodic=False)
    compressed = np.array([[0.0, 0.0], [0.9, 0.0]])   # ℓ<ℓ0 → T=0
    assert M_up.tensions_and_forces(net, compressed)[0][0] == 0.0
    assert np.abs(M_up.material_stiffness(net, compressed).toarray()).max() <= 1e-14
    taut = np.array([[0.0, 0.0], [1.1, 0.0]])
    assert np.abs(M_up.material_stiffness(net, taut).toarray()).max() > 1.0


def test_model_identity_separated():
    report = build_report()
    up, ref = report["identity"]["upstream"], report["identity"]["reference"]
    assert up["package"] == "cdsi-lab" and up["version"]
    assert ref["module"] == "cdsi.reference" and ref["derivation"]
    for r in report["quantities"]:
        assert r["impl"]["impl"] == "upstream"
        assert r["impl"]["module"].startswith("cdsi.")


def test_findings_all_adjudicated():
    report = build_report()
    st = {f["id"]: f["status"] for f in report["adjudicated_findings"]}
    assert st["F1"] == "RESOLVED"
    assert st["F2"] == "RESOLVED_AS_DOCUMENTATION"
    assert st["F3"] == "RESOLVED"


def test_report_is_deterministic_same_machine():
    """同机同输入：逐字节确定（真实重复调用两次生成器）。"""
    a = json.dumps(build_report(), ensure_ascii=False, indent=1, sort_keys=True)
    b = json.dumps(build_report(), ensure_ascii=False, indent=1, sort_keys=True)
    assert a == b, "生成器含墙钟或随机性，违背确定性声明"


def test_committed_report_matches_live_semantics():
    """跨平台只比语义：判定、数量集合、身份、发现状态必须一致。

    刻意不逐字节比：实测 Windows/ubuntu 的 numpy/BLAS 末位差异连量化到
    6 位都不能完全屏蔽，逐字节断言会在 CI 上假红——这是上一轮 CI 教出来的。
    """
    from tools.t2_consistency import semantic_view
    committed = json.loads(REPORT_PATH.read_text(encoding="utf-8"))
    live = build_report()
    assert semantic_view(committed) == semantic_view(live), \
        "磁盘报告与现场重建在判定/身份/发现状态上不一致"
    assert set(r["quantity"] for r in committed["quantities"]) == \
        set(r["quantity"] for r in live["quantities"])


def test_harness_bites_when_reference_is_broken(monkeypatch):
    orig = reference.compatibility

    def broken(net, nodes):
        return orig(net, nodes) * 1.001

    monkeypatch.setattr(reference, "compatibility", broken)
    report = build_report()
    assert report["all_conforming"] is False
    assert any(r["quantity"].startswith("B_rest") and r["verdict"] == "INCONSISTENT"
               for r in report["quantities"])