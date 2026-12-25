"""Study 6 analysis, as in protocols/06-reading-instructions.md."""
import csv, json, random
import numpy as np

sample = json.load(open("data/study6/sample.json", encoding="utf-8"))
reads = {}
for reader in "AB":
    codes = {}
    for b in range(1, 7):
        codes.update(json.load(open(f"data/study6/{reader}{b}.json", encoding="utf-8")))
    missing = [x["id"] for x in sample if codes.get(str(x["id"])) not in set("NDMAU")]
    assert not missing, (reader, missing[:5])
    reads[reader] = [codes[str(x["id"])] for x in sample]
A, B = reads["A"], reads["B"]
rng = np.random.default_rng(20261224)


def share(flags):
    """flags: one 0/1/None per sampled item; review-cluster bootstrap."""
    by = {}
    for x, f in zip(sample, flags):
        if f is not None:
            by.setdefault(x["review"], []).append(int(f))
    s = np.array([sum(v) for v in by.values()], float)
    n = np.array([len(v) for v in by.values()], float)
    d = rng.integers(0, len(n), (2000, len(n)))
    lo, hi = np.percentile(s[d].sum(1) / n[d].sum(1), [2.5, 97.5])
    return {"n": int(n.sum()), "events": int(s.sum()), "reviews": len(n), "share": round(float(s.sum() / n.sum()), 4),
            "ci95": [round(float(lo), 4), round(float(hi), 4)]}


judge = [a != "U" and b != "U" for a, b in zip(A, B)]
none = lambda c: c in "MA"
both = [(none(a) and none(b)) if j else None for a, b, j in zip(A, B, judge)]
pairs = [(none(a), none(b)) for a, b, j in zip(A, B, judge) if j]
po = np.mean([x == y for x, y in pairs])
pa, pb = np.mean([x for x, _ in pairs]), np.mean([y for _, y in pairs])
pe = pa * pb + (1 - pa) * (1 - pb)
out = {"sampled": len(sample), "judgeable": sum(judge), "primary_no_result_both": share(both),
       "no_result_either": share([(none(a) or none(b)) if j else None for a, b, j in zip(A, B, judge)]),
       "reader_A": share([none(a) if a != "U" else None for a in A]),
       "reader_B": share([none(b) if b != "U" else None for b in B]),
       "no_numbers_both": share([(a != "N" and b != "N") if j else None for a, b, j in zip(A, B, judge)]),
       "kappa_result_vs_none": round(float((po - pe) / (1 - pe)), 3),
       "agreement_five_codes": round(float(np.mean([a == b for a, b in zip(A, B)])), 3),
       "codes": {r: {c: reads[r].count(c) for c in "NDMAU"} for r in "AB"}}
out["criterion_lower_bound_above_0.20"] = bool(out["primary_no_result_both"]["ci95"][0] > 0.20)
json.dump(out, open("results/abstract_outcomes.json", "w"), indent=1)

pick = random.Random(20261225).sample(sample, 100)
with open("results/private/study6_human_check.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["id", "review_title", "outcome", "abstracts", "your_code_N_D_M_A_U"])
    for x in pick:
        cells = [x["id"], x["review_title"], x["outcome"], " || ".join(x["abstracts"])]
        w.writerow(["'" + c if isinstance(c, str) and c[:1] in "=+@-" else c for c in cells] + [""])
print(json.dumps(out, indent=1))
