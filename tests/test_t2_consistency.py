"""T2/T3 一致性验证（plan1《全账号科研工程体系实施方案》§4.6）。

三个不可妥协的性质：
1. 参考实现与上游在**静止位形**一致（这是对照有效的底线）；
2. 上游大位移变体的已知分歧被**逐字节冻结在报告里**（上游若修复，
   报告随实现变化、本测试会提醒更新 known_findings——这是故意的）；
3. harness 本身有牙：参考实现被替换成错的东西时报告必须翻转。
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


def test_rest_configuration_consistent():
    """静止位形：B 与 K_m 必须一致 —— 参考实现有效性的底线。"""
    net, _ = _golden_square()
    assert np.abs(M_up.compatibility_matrix(net).toarray()
                  - R.compatibility(net, net.nodes)).max() <= 1e-12
    assert np.abs(M_up.material_stiffness(net).toarray()
                  - R.material_stiffness(net, net.nodes)).max() <= 1e-9


def test_displaced_compatibility_fixed_and_locked():
    """F1 修复的回归锁：大位移 B 必须与参考逐元素一致（max_abs=0）。

    若有人回退 `_compatibility_matrix_at`，本测试与报告同时变红。
    """
    report = build_report()
    row = next(r for r in report["quantities"]
               if r["quantity"] == "K_m_displaced[方格 L=4]")
    assert row["verdict"] == "CONSISTENT", "F1 修复被回退！"
    assert row["max_abs"] <= 1e-9

    net, nodes = _golden_square()
    live = float(np.abs(M_up._compatibility_matrix_at(net, nodes).toarray()
                        - R.compatibility(net, nodes)).max())
    assert live <= 1e-12, "大位移 B 与契约参考不一致（F1 回退）"


def test_force_sign_and_tangent_findings_are_frozen():
    """F2/F3 冻结：上游若修复符号或几何刚度公式，报告翻转、
    本测试失败 —— 那是提醒你更新 known_findings，不是回归。"""
    report = build_report()
    assert report["all_conforming"] is False
    inconsistent = set(report["inconsistent_quantities"])
    assert "forces_contract_sign[方格 L=4, 位移位形]" in inconsistent
    assert "K_total_displaced[方格 L=4]（上游解析 vs 契约力函数中心差分）" in inconsistent
    ids = {f["id"]: f["status"] for f in report["known_findings"]}
    assert ids["F1"] == "RESOLVED"
    assert ids["F2"].startswith("OPEN")
    assert ids["F3"].startswith("OPEN")

    # 报告与现场复算一致（报告不是手工写的静态文件）
    net, nodes = _golden_square()
    live = float(np.abs(M_up.tensions_and_forces(net, nodes)[1]
                        - R.internal_forces(net, nodes)).max())
    row = next(r for r in report["quantities"]
               if r["quantity"] == "forces_contract_sign[方格 L=4, 位移位形]")
    assert abs(row["max_abs"] - live) <= 1e-12


def test_ridge_and_geometry_consistent():
    report = build_report()
    ok = {r["quantity"]: r["verdict"] for r in report["quantities"]}
    assert ok["ridge_weights[seed=7, N=200×10→3]"] == "CONSISTENT"
    assert ok["sim_dim[k=3, r=0.46]"] == "CONSISTENT"


def test_model_identity_separated():
    """模型身份分离：报告里两套实现的身份必须各自完整、互不混写。"""
    report = build_report()
    up, ref = report["identity"]["upstream"], report["identity"]["reference"]
    assert up["package"] == "cdsi-lab" and up["version"]
    assert ref["module"] == "cdsi.reference" and ref["derivation"]
    for r in report["quantities"]:
        assert r["impl"]["impl"] in ("upstream",)
        assert r["impl"]["module"].startswith("cdsi.")


def test_report_is_deterministic(tmp_path):
    a = json.dumps(build_report(), ensure_ascii=False, indent=1, sort_keys=True)
    b = json.dumps(build_report(), ensure_ascii=False, indent=1, sort_keys=True)
    assert a == b
    committed = REPORT_PATH.read_text(encoding="utf-8")
    assert committed == a + "\n", "磁盘上的报告与现场重建不一致（生成器或实现变了）"


def test_harness_bites_when_reference_is_broken(tmp_path, monkeypatch):
    """负向注入：把参考实现的 compatibility 换成错的 → 报告必须翻转。"""
    orig = reference.compatibility

    def broken(net, nodes):
        return orig(net, nodes) * 1.001

    monkeypatch.setattr(reference, "compatibility", broken)
    report = build_report()
    assert report["all_conforming"] is False
    assert any(r["quantity"].startswith("B_rest") and r["verdict"] == "INCONSISTENT"
               for r in report["quantities"])
