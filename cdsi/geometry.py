"""Finite self-similar ring hierarchies with explicit resource and geometry checks."""
from __future__ import annotations
from dataclasses import dataclass
from math import cos, sin, pi, log, exp
from typing import Iterator
import numpy as np

@dataclass(frozen=True)
class Ring:
    x: float
    y: float
    radius: float
    level: int
    parent: int | None

def validate_parameters(k: int, r: float, levels: int, radius: float = 1.0) -> None:
    if isinstance(k, bool) or int(k) != k or k < 1:
        raise ValueError("k must be a positive integer")
    if not (0.0 < r < 1.0):
        raise ValueError("r must lie strictly between 0 and 1")
    if isinstance(levels, bool) or int(levels) != levels or levels < 0:
        raise ValueError("levels must be a non-negative integer")
    if not np.isfinite(radius) or radius <= 0:
        raise ValueError("radius must be finite and positive")

def ring_count(k: int, levels: int) -> int:
    """Number of rings for levels 0..levels-1; O(1), no materialization."""
    if k < 1 or levels < 0:
        raise ValueError("k >= 1 and levels >= 0 required")
    if levels == 0:
        return 0
    if k == 1:
        return levels
    return (k**levels - 1) // (k - 1)

def similarity_dimension(k: int, r: float) -> float:
    if k < 1 or not (0 < r < 1):
        raise ValueError("k >= 1 and 0 < r < 1 required")
    return log(k) / log(1.0 / r)

def total_boundary_length(k: int, r: float, levels: int, radius: float = 1.0) -> float:
    """Sum of circumferences of all generated rings, levels 0..levels-1."""
    validate_parameters(k, r, levels, radius)
    q = k * r
    if levels == 0:
        return 0.0
    if abs(q - 1.0) < 1e-14:
        return 2*pi*radius*levels
    # Stable finite geometric sum.
    return 2*pi*radius * np.expm1(levels*np.log(q))/np.expm1(np.log(q))

def sibling_overlap(k: int, r: float, atol: float = 1e-12) -> bool:
    """Whether equal-radius siblings overlap under the radial placement rule."""
    if k < 2:
        return False
    validate_parameters(k, r, 1)
    min_center_distance = 2*(1-r)*sin(pi/k)
    return min_center_distance < 2*r - atol

def iter_rings(levels: int, k: int = 3, r: float = 0.46,
               radius: float = 1.0, max_rings: int = 100_000) -> Iterator[Ring]:
    """Lazy depth-first iterator. Refuses explosive expansions before allocating."""
    validate_parameters(k, r, levels, radius)
    count = ring_count(k, levels)
    if count > max_rings:
        raise MemoryError(f"requested {count:,} rings exceeds max_rings={max_rings:,}; "
                          "use analytic summaries or lower levels")
    if levels == 0:
        return
    stack = [(0.0, 0.0, radius, 0, None)]
    idx = 0
    while stack:
        x, y, rad, level, parent = stack.pop()
        this_id = idx
        idx += 1
        yield Ring(x, y, rad, level, parent)
        if level + 1 < levels:
            # Reverse order makes yielded children appear in increasing angle.
            for j in reversed(range(k)):
                a = 2*pi*j/k
                stack.append((x + rad*(1-r)*cos(a),
                              y + rad*(1-r)*sin(a),
                              rad*r, level+1, this_id))

def hierarchy_summary(k: int, r: float, levels: int, radius: float = 1.0) -> dict:
    validate_parameters(k, r, levels, radius)
    q = k*r
    return {
        "k": k, "r": r, "levels": levels,
        "ring_count": ring_count(k, levels),
        "similarity_dimension": similarity_dimension(k, r),
        "kr": q,
        "finite_boundary_length": total_boundary_length(k, r, levels, radius),
        "infinite_boundary_sum_converges": q < 1.0,
        "sibling_overlap": sibling_overlap(k, r),
        "interpretation": (
            "finite truncation is mathematically well-defined"
            if levels > 0 else "empty hierarchy"
        )
    }
