"""Minimal tension-only spring-lattice proxy; not a validated continuum solver."""
from __future__ import annotations
import numpy as np

def square_lattice(n: int, diagonal=False):
    if n < 2:
        raise ValueError("n must be >= 2")
    nodes = np.array([(i, j) for j in range(n) for i in range(n)], dtype=float)
    edges = []
    for j in range(n):
        for i in range(n):
            a = j*n+i
            if i+1 < n: edges.append((a, a+1))
            if j+1 < n: edges.append((a, a+n))
            if diagonal and i+1<n and j+1<n:
                edges.extend([(a, a+n+1), (a+1, a+n)])
    return nodes, np.asarray(edges, dtype=int)

def active_edge_statistics(nodes, edges, displacement, prestrain=0.0,
                           tension_only=True, tol=1e-10):
    """Compute edge strain and active coordination after a prescribed displacement."""
    nodes = np.asarray(nodes, float)
    edges = np.asarray(edges, int)
    u = np.asarray(displacement, float)
    if u.shape != nodes.shape:
        raise ValueError("displacement must have same shape as nodes")
    if edges.ndim != 2 or edges.shape[1] != 2:
        raise ValueError("edges must have shape (m,2)")
    if len(edges) and (edges.min()<0 or edges.max()>=len(nodes)):
        raise ValueError("edge index out of bounds")
    delta0 = nodes[edges[:,1]] - nodes[edges[:,0]]
    delta = (nodes+u)[edges[:,1]] - (nodes+u)[edges[:,0]]
    L0 = np.linalg.norm(delta0, axis=1)
    L = np.linalg.norm(delta, axis=1)
    strain = (L-L0)/np.maximum(L0, tol) + prestrain
    active = strain > tol if tension_only else np.ones(len(edges), dtype=bool)
    degree = np.zeros(len(nodes), dtype=float)
    for a,b in edges[active]:
        degree[a] += 1
        degree[b] += 1
    return {
        "edge_strain": strain,
        "active_edges": active,
        "active_edge_fraction": float(active.mean()) if len(active) else 0.0,
        "mean_active_coordination": float(degree.mean()),
        "coordination_by_node": degree,
        "n_edges": int(len(edges)),
        "n_active_edges": int(active.sum())
    }

def finite_difference_tangent_stiffness(force_fn, x, eps=1e-6):
    """Central finite-difference Jacobian of a user-supplied force function."""
    x = np.asarray(x, float)
    if eps <= 0:
        raise ValueError("eps must be positive")
    f0 = np.asarray(force_fn(x), float)
    J = np.empty((f0.size, x.size), float)
    for j in range(x.size):
        step = np.zeros_like(x); step[j] = eps
        J[:,j] = (np.asarray(force_fn(x+step))-np.asarray(force_fn(x-step))).ravel()/(2*eps)
    return J
