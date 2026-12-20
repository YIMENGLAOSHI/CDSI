import numpy as np
from cdsi.reservoir import LeakyReservoir, ridge_fit, ridge_predict, nrmse

def test_reservoir_shapes_and_readout():
    rng=np.random.default_rng(1)
    u=rng.normal(size=300)
    model=LeakyReservoir(n_nodes=20, seed=1)
    X=model.run(u)
    assert X.shape == (300,20)
    w=ridge_fit(X[:200],u[:200])
    p=ridge_predict(X[200:],w)
    assert p.shape == (100,)
    assert np.isfinite(nrmse(u[200:],p))
