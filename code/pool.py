"""Random-effects pooling as frozen in protocols/03-conclusions.md."""
import numpy as np
from scipy import stats


def tau2_reml(y, v):
    """REML by Fisher scoring, started at the DerSimonian-Laird value."""
    k = len(y)
    w = 1 / v
    q = np.sum(w * (y - np.sum(w * y) / w.sum()) ** 2)
    t = max(0.0, (q - (k - 1)) / (w.sum() - np.sum(w ** 2) / w.sum()))
    for _ in range(500):
        w = 1 / (v + t)
        r = y - np.sum(w * y) / w.sum()
        tr_p = w.sum() - np.sum(w ** 2) / w.sum()
        tr_pp = np.sum(w ** 2) - 2 * np.sum(w ** 3) / w.sum() + (np.sum(w ** 2) / w.sum()) ** 2
        step = (np.sum((w * r) ** 2) - tr_p) / tr_pp
        new = max(0.0, t + step)
        if abs(new - t) < 1e-10:
            return new
        t = new
    return t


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
