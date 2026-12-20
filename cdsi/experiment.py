"""Reproducible parameter sweeps; outputs are software-proxy diagnostics only."""
from __future__ import annotations
import numpy as np
from .mechanics import square_lattice, active_edge_statistics

def prestrain_sweep(n=12, values=None, seed=3):
    if values is None: values = np.linspace(-0.01, 0.03, 21)
    nodes, edges = square_lattice(n, diagonal=False)
    rng = np.random.default_rng(seed)
    # A fixed small random displacement field avoids a perfectly symmetric special case.
    displacement = 0.015*rng.normal(size=nodes.shape)
    rows = []
    for T in values:
        s = active_edge_statistics(nodes, edges, displacement, prestrain=float(T))
        rows.append((float(T), s["active_edge_fraction"],
                     s["mean_active_coordination"], s["n_active_edges"]))
    return np.asarray(rows, dtype=float)
