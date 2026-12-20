"""Numerically defensive Fisher-information and local observability diagnostics."""
from __future__ import annotations
import numpy as np

def fisher_information(jacobians, covariances):
    """F = sum H.T @ R^-1 @ H; covariance matrices must be SPD."""
    if len(jacobians) == 0 or len(jacobians) != len(covariances):
        raise ValueError("provide equally sized, non-empty Jacobian/covariance lists")
    n_state = None
    F = None
    for H, R in zip(jacobians, covariances):
        H = np.asarray(H, dtype=float)
        R = np.asarray(R, dtype=float)
        if H.ndim != 2 or R.shape != (H.shape[0], H.shape[0]):
            raise ValueError("H must be 2D and R must match its measurement dimension")
        if not np.all(np.isfinite(H)) or not np.all(np.isfinite(R)):
            raise ValueError("inputs must be finite")
        if not np.allclose(R, R.T, atol=1e-10):
            raise ValueError("measurement covariance R must be symmetric")
        try:
            L = np.linalg.cholesky(R)
        except np.linalg.LinAlgError as exc:
            raise ValueError("measurement covariance R must be positive definite") from exc
        if n_state is None:
            n_state = H.shape[1]
            F = np.zeros((n_state, n_state))
        elif H.shape[1] != n_state:
            raise ValueError("all Jacobians must share the same state dimension")
        # Solve R X = H rather than explicitly forming R^-1.
        X = np.linalg.solve(R, H)
        F += H.T @ X
    return 0.5*(F+F.T)

def observability_report(F, rtol=1e-10):
    """Report rank/spectrum/conditioning; no arbitrary universal strength labels."""
    F = np.asarray(F, dtype=float)
    if F.ndim != 2 or F.shape[0] != F.shape[1] or not np.all(np.isfinite(F)):
        raise ValueError("F must be a finite square matrix")
    if not np.allclose(F, F.T, atol=1e-8):
        raise ValueError("F must be symmetric")
    eig = np.linalg.eigvalsh(F)
    scale = max(float(np.max(np.abs(eig))), 1.0)
    if eig.min() < -rtol*scale:
        raise ValueError("Fisher information must be positive semidefinite")
    eig = np.clip(eig, 0.0, None)
    tol = rtol * max(float(eig.max()), 1.0)
    positive = eig[eig > tol]
    rank = int(positive.size)
    cond = float(positive.max()/positive.min()) if rank else float("inf")
    crlb = np.full_like(eig, np.inf)
    np.divide(1.0, eig, out=crlb, where=eig > tol)
    return {
        "eigenvalues_ascending": eig,
        "rank": rank,
        "state_dimension": F.shape[0],
        "nullity": F.shape[0]-rank,
        "condition_number_observable_subspace": cond,
        "crlb_eigenvalues": crlb,
        "locally_fully_observable": rank == F.shape[0],
        "warning": "local linearized identifiability only; not a guarantee of global observability"
    }
