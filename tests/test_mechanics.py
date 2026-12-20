import numpy as np
from cdsi.mechanics import square_lattice, active_edge_statistics

def test_square_lattice():
    nodes, edges = square_lattice(4)
    assert len(nodes)==16 and len(edges)==24
    s=active_edge_statistics(nodes, edges, np.zeros_like(nodes), prestrain=.01)
    assert s["n_active_edges"]==24
    assert s["mean_active_coordination"]==3.0
