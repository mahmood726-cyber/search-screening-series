"""Studies 2 and 3 as frozen, with amendments."""
import json
import numpy as np
import pyreadr
from effects import identify
from match import label_parts
from pool import pool, material_change
from presence import load, CARDIO, NCT

reviews, status, n_registry = load()
cardio = {cd for cd, r in reviews.items() if CARDIO.search(r.get("title", ""))}
rng = np.random.default_rng(20261224)


def share(flags_by_review):
    """flags_by_review: {review: [0/1, ...]}; share with a review-cluster bootstrap interval."""
    s = np.array([sum(v) for v in flags_by_review.values() if v], float)
    n = np.array([len(v) for v in flags_by_review.values() if v], float)
    if not len(n):
        return None
    d = rng.integers(0, len(n), (2000, len(n)))
    lo, hi = np.percentile(s[d].sum(1) / n[d].sum(1), [2.5, 97.5])
    return {"n": int(n.sum()), "events": int(s.sum()), "reviews": len(n), "share": round(float(s.sum() / n.sum()), 4),
            "ci95": [round(float(lo), 4), round(float(hi), 4)]}


# Study 2
def cover(keep, value, nct_rule=True):
    out = {}
    for cd, labels in status.items():
        vals = []
        for label, st in labels.items():
            if not nct_rule and NCT.search(label.upper()):
                st = "unresolved"
            if keep(cd, label):
                v = value(st)
                if v is not None:
                    vals.append(v)
        out[cd] = vals
    return share(out)


present = lambda st: None if st == "unresolved" else int(st in ("pubmed", "registry_only"))
every = lambda cd, label: True


def decade(label):
    p = label_parts(label)  # not any four digits: registry numbers are not years
    return f"{p[1] // 10 * 10}s" if p else "none"


two = {
    "primary": cover(every, present),
    "without_nct_label_rule": cover(every, present, nct_rule=False),
    "pubmed_alone": cover(every, lambda st: None if st == "unresolved" else int(st == "pubmed")),
    "registry_increment": cover(every, lambda st: None if st == "unresolved" else int(st == "registry_only")),
    "unresolved_counted_absent": cover(every, lambda st: int(st in ("pubmed", "registry_only"))),
    "unresolved_counted_present": cover(every, lambda st: int(st != "absent")),
    "cardiology": cover(lambda cd, l: cd in cardio, present),
    "by_decade": {d: cover(lambda cd, l, d=d: decade(l) == d, present)
                  for d in sorted({decade(l) for m in status.values() for l in m})},
}
two["criterion_lower_bound_at_least_0.95"] = bool(two["primary"]["ci95"][0] >= 0.95)
two["cardiology_reviews"] = len(cardio)
two["registry_records_in_snapshot"] = n_registry
json.dump(two, open("results/coverage.json", "w"), indent=1)
print(json.dumps({k: v for k, v in two.items() if k != "by_decade"}))
print(json.dumps(two["by_decade"]))

# Study 3
rows_out, counts = [], {"analyses": 0, "measure_not_reproduced": 0, "duplicate_study": 0, "under_two_studies": 0}
for cd, review in reviews.items():
    if cd not in status:
        continue
    data = next(iter(pyreadr.read_r(review["file"]).values()))
    first = True
    for key, g in data.groupby(["Analysis.group", "Analysis.number"], sort=True):
        counts["analyses"] += 1
        is_first, first = first, False
        measure, effects = identify(g.to_dict("records"))
        if measure is None:
            counts["measure_not_reproduced"] += 1
            continue
        used = [(str(s), e) for s, e in zip(g["Study"], effects) if e and np.isfinite(e[0]) and e[1] > 0]
        names = [s for s, _ in used]
        if len(set(names)) != len(names):
            counts["duplicate_study"] += 1
            continue
        if len(used) < 2:
            counts["under_two_studies"] += 1
            continue
        rows_out.append((cd, is_first, measure, [status[cd].get(s, "unresolved") for s in names],
                         np.array([e for _, e in used], float)))


def changes(mode="strict", hksj=True, fixed=False, only=lambda *a: True, outcome="material"):
    """mode: strict (all studies resolved), unresolved_absent, unresolved_present."""
    out = {}
    for cd, is_first, measure, st, e in rows_out:
        if mode == "strict" and "unresolved" in st:
            continue
        gone = {"absent"} | ({"unresolved"} if mode == "unresolved_absent" else set())
        keep = np.array([s not in gone for s in st])
        if not only(cd, is_first, keep):
            continue
        before = pool(e[:, 0], e[:, 1], hksj=hksj, fixed=fixed)
        if keep.all():
            flag = 0
        else:
            after = pool(e[keep, 0], e[keep, 1], hksj=hksj, fixed=fixed) if keep.any() else None
            if outcome == "material":
                flag = int(material_change(before, after))
            else:
                flag = int(after is None or abs(after[0] - before[0]) > 0.5 * before[1])
        out.setdefault(cd, []).append(flag)
    return share(out)


three = {"eligibility": counts, "poolable": len(rows_out),
         "primary": changes(),
         "shift_over_half_se": changes(outcome="shift"),
         "first_analysis_only": changes(only=lambda cd, f, k: f),
         "fixed_effect": changes(fixed=True),
         "wald": changes(hksj=False),
         "analyses_that_lost_a_study": changes(only=lambda cd, f, k: not k.all()),
         "unresolved_counted_absent": changes(mode="unresolved_absent"),
         "unresolved_counted_present": changes(mode="unresolved_present"),
         "cardiology": changes(only=lambda cd, f, k: cd in cardio)}
three["criterion_upper_bound_at_most_0.05"] = bool(three["primary"]["ci95"][1] <= 0.05)
json.dump(three, open("results/conclusions.json", "w"), indent=1)
print(json.dumps(three))
