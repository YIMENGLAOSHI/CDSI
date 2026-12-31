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


def test_displaced_stiffness_discrepancy_is_real_and_frozen():
    """大位移变体的分歧真实存在且被报告冻结。

    若上游修复了 `_compatibility_matrix_at`，报告的 verdict 会翻转、
    本测试失败 —— 那是提醒你更新 known_findings，不是回归。
    """
    report = build_report()
    assert report["all_conforming"] is False
    assert "K_m_displaced[方格 L=4]" in report["inconsistent_quantities"]
    finding = report["known_findings"][0]
    assert "_compatibility_matrix_at" in finding["root_cause"]
    assert "E=1" in finding["scope"]

    # 逐例核对报告与现场复算一致（报告不是手工写的静态文件）
    net, nodes = _golden_square()
    live = float(np.abs(M_up.material_stiffness(net, nodes).toarray()
                        - R.material_stiffness(net, nodes)).max())
    row = next(r for r in report["quantities"]
               if r["quantity"] == "K_m_displaced[方格 L=4]")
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
