import numpy as np
from scipy.optimize import minimize_scalar
from pool import tau2_reml, pool, material_change


def neg_restricted_loglik(t, y, v):
    w = 1 / (v + t)
    mu = np.sum(w * y) / w.sum()
    return 0.5 * (np.sum(np.log(v + t)) + np.log(w.sum()) + np.sum(w * (y - mu) ** 2))


def test_reml_matches_direct_optimisation():
    rng = np.random.default_rng(1)
    for _ in range(200):
        k = int(rng.integers(2, 15))
        v = rng.uniform(0.01, 0.5, k)
        y = rng.normal(0.2, np.sqrt(v + rng.uniform(0, 0.5)))
        got = tau2_reml(y, v)
        best = minimize_scalar(neg_restricted_loglik, args=(y, v), bounds=(0, 50), method="bounded",
                               options={"xatol": 1e-10}).x
        assert neg_restricted_loglik(got, y, v) <= neg_restricted_loglik(best, y, v) + 1e-7


def test_single_study_uses_wald():
    mu, se, half = pool([0.3], [0.04])
    assert (mu, se) == (0.3, 0.2) and abs(half - 0.392) < 1e-3


def test_material_change():
    assert material_change((1.0, 0.1, 0.2), None)
    assert material_change((1.0, 0.1, 0.2), (0.1, 0.1, 0.2))
    assert not material_change((0.1, 0.1, 0.2), (-0.1, 0.1, 0.2))
    assert material_change((1.0, 0.1, 0.2), (-1.0, 0.1, 0.2))


def test_reml_with_very_unequal_variances():
    y, v = np.array([0.1, 2.0, -1.5]), np.array([1e-8, 4.0, 9.0])
    got = tau2_reml(y, v)
    grid = np.concatenate([[0], np.logspace(-10, 3, 20000)])
    assert neg_restricted_loglik(got, y, v) <= min(neg_restricted_loglik(t, y, v) for t in grid) + 1e-6
