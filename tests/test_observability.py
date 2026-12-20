import numpy as np
import pytest
from cdsi.observability import fisher_information, observability_report

def test_full_rank_information():
    H = np.eye(2)
    F = fisher_information([H], [np.eye(2)])
    r = observability_report(F)
    assert r["rank"] == 2 and r["locally_fully_observable"]

def test_rank_deficiency():
    H = np.array([[1.,0.]])
    F = fisher_information([H], [np.eye(1)])
    r = observability_report(F)
    assert r["rank"] == 1 and r["nullity"] == 1

def test_reject_bad_covariance():
    with pytest.raises(ValueError):
        fisher_information([np.eye(2)], [np.array([[1,2],[2,1]])])
