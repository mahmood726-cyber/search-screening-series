"""Per-study effects and the measure that reproduces the review's own values (protocols/03-conclusions.md)."""
import numpy as np

RATIOS = {"RR", "OR", "PETO"}


def binary(a, n1, c, n2, measure):
    """(estimate, variance); ratios on the log scale. None if not estimable."""
    b, d = n1 - a, n2 - c
    if min(a, b, c, d) < 0 or n1 <= 0 or n2 <= 0:
        return None
    if measure == "PETO":
        n, m = n1 + n2, a + c
        v = n1 * n2 * m * (n - m) / (n ** 2 * (n - 1)) if n > 1 else 0
        return ((a - n1 * m / n) / v, 1 / v) if v > 0 else None
    if measure != "RD" and ((a == 0 and c == 0) or (b == 0 and d == 0)):
        return None
    zero = min(a, b, c, d) == 0
    if zero:
        a, b, c, d = (x + 0.5 for x in (a, b, c, d))
        n1, n2 = a + b, c + d
    if measure == "RD":
        p, q = a / n1, c / n2
        if zero:  # the point estimate uses the raw counts
            p, q = (a - 0.5) / (n1 - 1), (c - 0.5) / (n2 - 1)
        v = (a * b / n1 ** 3) + (c * d / n2 ** 3)
        return p - q, v
    if measure == "OR":
        return np.log(a * d / (b * c)), 1 / a + 1 / b + 1 / c + 1 / d
    return np.log((a / n1) / (c / n2)), 1 / a - 1 / n1 + 1 / c - 1 / n2


def continuous(m1, s1, n1, m2, s2, n2, measure):
    if n1 < 1 or n2 < 1 or s1 < 0 or s2 < 0 or n1 + n2 < 3:
        return None
    if measure == "MD":
        v = s1 ** 2 / n1 + s2 ** 2 / n2
        return (m1 - m2, v) if v > 0 else None
    n = n1 + n2
    sp = np.sqrt(((n1 - 1) * s1 ** 2 + (n2 - 1) * s2 ** 2) / (n - 2))
    if sp == 0:
        return None
    g = (m1 - m2) / sp * (1 - 3 / (4 * n - 9))
    return g, n / (n1 * n2) + g ** 2 / (2 * (n - 3.94))


def shown(effect, measure):
    return np.exp(effect) if measure in RATIOS else effect


def identify(rows):
    """rows: dicts of the data columns. Returns (measure, [(y, v) or None]) or (None, None)."""
    def num(r, k):
        x = r.get(k)
        return float(x) if x is not None and str(x) != "" and np.isfinite(float(x)) else None

    def get(r, keys):
        vals = [num(r, k) for k in keys]
        return None if any(x is None for x in vals) else vals

    cont = ["Experimental.mean", "Experimental.SD", "Experimental.N", "Control.mean", "Control.SD", "Control.N"]
    bin_ = ["Experimental.cases", "Experimental.N", "Control.cases", "Control.N"]
    if all(get(r, ["GIV.Mean", "GIV.SE"]) and num(r, "GIV.SE") > 0 for r in rows):
        logged = sum(1 for r in rows if num(r, "Mean") is not None
                     and np.isclose(np.exp(num(r, "GIV.Mean")), num(r, "Mean"), rtol=0.01, atol=1e-6))
        return ("GIV-ratio" if logged >= 0.9 * len(rows) else "GIV",
                [(num(r, "GIV.Mean"), num(r, "GIV.SE") ** 2) for r in rows])
    for cols, measures, fn in ((cont, ["MD", "SMD"], continuous), (bin_, ["RR", "OR", "PETO", "RD"], binary)):
        usable = [get(r, cols) for r in rows]
        if not any(usable):
            continue
        for measure in measures:
            effects = [fn(*u, measure) if u else None for u in usable]
            checks = [np.isclose(shown(e[0], measure), num(r, "Mean"), rtol=0.01, atol=0.001)
                      for r, e in zip(rows, effects) if e and num(r, "Mean") is not None]
            if checks and sum(checks) >= 0.9 * len(checks):
                return measure, effects
    return None, None
