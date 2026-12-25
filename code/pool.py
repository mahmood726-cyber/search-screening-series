"""Random-effects pooling as frozen in protocols/03-conclusions.md."""
import numpy as np
from scipy import optimize, stats


def neg_restricted_loglik(t, y, v):
    w = 1 / (v + t)
    mu = np.sum(w * y) / w.sum()
    return 0.5 * (np.sum(np.log(v + t)) + np.log(w.sum()) + np.sum(w * (y - mu) ** 2))


def tau2_reml(y, v):
    """REML: direct minimisation of the restricted likelihood (grid, then bounded search around the best point)."""
    hi = 10 * (np.var(y) + v.mean())
    if not hi > 0:
        return 0.0
    grid = np.concatenate([[0.0], hi * np.logspace(-9, 0, 40)])
    values = [neg_restricted_loglik(t, y, v) for t in grid]
    j = int(np.argmin(values))
    res = optimize.minimize_scalar(neg_restricted_loglik, args=(y, v), method="bounded",
                                   bounds=(grid[max(j - 1, 0)], grid[min(j + 1, len(grid) - 1)]),
                                   options={"xatol": 1e-12 * hi})
    return float(res.x) if res.fun < values[j] else float(grid[j])


def pool(y, v, hksj=True, fixed=False):
    """(estimate, standard error, half-width of the 95% interval)."""
    y, v = np.asarray(y, float), np.asarray(v, float)
    k = len(y)
    z = stats.norm.ppf(0.975)
    t = 0.0 if (fixed or k == 1) else tau2_reml(y, v)
    w = 1 / (v + t)
    mu = np.sum(w * y) / w.sum()
    se = np.sqrt(1 / w.sum())
    if hksj and not fixed and k > 1:
        se *= np.sqrt(max(1.0, np.sum(w * (y - mu) ** 2) / (k - 1)))
        return mu, se, stats.t.ppf(0.975, k - 1) * se
    return mu, se, z * se


def material_change(before, after):
    """before/after: (estimate, se, half-width), no-effect value 0; after is None if no study is left."""
    if after is None:
        return True
    sig = [abs(m) > h for m, _, h in (before, after)]
    return sig[0] != sig[1] or (any(sig) and np.sign(before[0]) != np.sign(after[0]))
