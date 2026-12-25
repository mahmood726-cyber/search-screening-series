import sys, numpy as np, runpy
sys.path.insert(0, "code")
import pool
from scipy.optimize import minimize_scalar
import pyreadr, json
from effects import identify

def nll(t, y, v):
    w = 1 / (v + t); mu = np.sum(w * y) / w.sum()
    return 0.5 * (np.sum(np.log(v + t)) + np.log(w.sum()) + np.sum(w * (y - mu) ** 2))

reviews = json.load(open("data/reviews.json", encoding="utf-8"))
bad = n = 0
for r in reviews.values():
    for _, g in next(iter(pyreadr.read_r(r["file"]).values())).groupby(["Analysis.group", "Analysis.number"]):
        m, eff = identify(g.to_dict("records"))
        e = np.array([x for x in (eff or []) if x and np.isfinite(x[0]) and x[1] > 0], float)
        if len(e) < 2: continue
        n += 1
        y, v = e[:, 0], e[:, 1]
        t = pool.tau2_reml(y, v)
        hi = 10 * (np.var(y) + v.mean()) + 1
        b = minimize_scalar(nll, args=(y, v), bounds=(0, hi), method="bounded", options={"xatol": 1e-12})
        best = min(b.fun, nll(0, y, v))
        bad += (not np.isfinite(t)) or nll(t, y, v) > best + 1e-4
print("analyses checked", n, "solver worse than direct optimisation", bad)
