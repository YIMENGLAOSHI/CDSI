import math
import pytest
from cdsi.geometry import (ring_count, similarity_dimension, total_boundary_length,
                           sibling_overlap, iter_rings, hierarchy_summary)

def test_ring_count_and_length():
    assert ring_count(3, 3) == 13
    assert math.isclose(total_boundary_length(2, .25, 4), 2*math.pi*(1+.5+.25+.125))

def test_dimension_and_overlap():
    assert math.isclose(similarity_dimension(3, .46), math.log(3)/math.log(1/.46))
    assert sibling_overlap(3, .465)
    assert not sibling_overlap(3, .46)

def test_guard_exponential_growth():
    with pytest.raises(MemoryError):
        list(iter_rings(30, k=3, max_rings=1000))

def test_summary_finite_truncation():
    s = hierarchy_summary(3,.46,5)
    assert s["ring_count"] == 121
    assert s["infinite_boundary_sum_converges"] is False
