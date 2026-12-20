"""A software proxy for testing readout methods before physical hardware exists."""
from __future__ import annotations
import numpy as np

class LeakyReservoir:
    def __init__(self, n_nodes=80, input_dim=1, spectral_radius=0.85,
                 leak=0.25, input_scale=0.6, seed=7):
        if n_nodes < 2 or input_dim < 1 or not (0 < leak <= 1):
            raise ValueError("invalid reservoir dimensions or leak")
        rng = np.random.default_rng(seed)
        W = rng.normal(size=(n_nodes,n_nodes))
        # Sparse-ish recurrent matrix; normalize its spectral radius.
        W *= (rng.random(W.shape) < min(0.12, 5/n_nodes))
        eigmax = np.max(np.abs(np.linalg.eigvals(W)))
        self.W = W * (spectral_radius/max(eigmax, 1e-12))
        self.Win = rng.normal(scale=input_scale, size=(n_nodes,input_dim))
        self.bias = rng.normal(scale=0.05, size=n_nodes)
        self.leak = leak
        self.state = np.zeros(n_nodes)

    def reset(self):
        self.state[:] = 0.0

    def run(self, inputs, washout=0):
        U = np.asarray(inputs, float)
        if U.ndim == 1: U = U[:,None]
        if U.ndim != 2 or U.shape[1] != self.Win.shape[1]:
            raise ValueError("inputs must have shape (time,input_dim)")
        states = []
        for u in U:
            target = np.tanh(self.W @ self.state + self.Win @ u + self.bias)
            self.state = (1-self.leak)*self.state + self.leak*target
            states.append(self.state.copy())
        X = np.asarray(states)
        return X[washout:]

def ridge_fit(X, Y, alpha=1e-5):
    X = np.asarray(X, float); Y = np.asarray(Y, float)
    if X.ndim != 2 or Y.shape[0] != X.shape[0] or alpha < 0:
        raise ValueError("incompatible X/Y or negative alpha")
    Xa = np.column_stack([np.ones(len(X)), X])
    reg = alpha*np.eye(Xa.shape[1]); reg[0,0] = 0
    return np.linalg.solve(Xa.T@Xa+reg, Xa.T@Y)

def ridge_predict(X, weights):
    X = np.asarray(X, float)
    Xa = np.column_stack([np.ones(len(X)), X])
    return Xa @ weights

def nrmse(y_true, y_pred):
    y = np.asarray(y_true, float); p = np.asarray(y_pred, float)
    denom = np.std(y)
    return float(np.sqrt(np.mean((y-p)**2))/denom) if denom > 0 else float("nan")

def delayed_copy_benchmark(seed=11, n_steps=2400, delay=5, n_nodes=80):
    """Synthetic sanity check: predict u[t-delay] from current reservoir state."""
    rng = np.random.default_rng(seed)
    u = rng.uniform(-1,1,n_steps)
    model = LeakyReservoir(n_nodes=n_nodes, seed=seed)
    X = model.run(u)
    target = np.roll(u, delay)
    cut = int(0.65*n_steps)
    Wout = ridge_fit(X[:cut], target[:cut], alpha=1e-4)
    pred = ridge_predict(X[cut:], Wout)
    score = nrmse(target[cut:], pred)
    return {"delay": delay, "nrmse_test": score, "states": X,
            "target": target, "prediction": pred}
