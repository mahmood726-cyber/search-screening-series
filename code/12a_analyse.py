"""Study 12a analysis. Fails unless every lookup is done. Writes results/chasing.json (summaries only)."""
import importlib, json, re
import numpy as np
from match import norm

f = importlib.import_module("12a_fetch")
reviews, status, matches, seeds = f.plan()
rng = np.random.default_rng(20261227)
seed_doi, epmc, cross, citers, target = (f.read(n) for n in
                                         ("seed_doi", "epmc_refs", "crossref_refs", "citers", "target_doi"))
pmids = sorted({p for m in seeds.values() for v in m.values() for p in v})
absent = [f"{cd}:{i}" for cd, m in status.items() for l, s in m.items() if s == "absent" for i in matches[cd][l]]
missing = {"seed_doi": sum(p not in seed_doi for p in pmids), "epmc_refs": sum(p not in epmc for p in pmids),
           "citers": sum(p not in citers for p in pmids), "target_doi": sum(k not in target for k in absent),
           "crossref_refs": sum(bool(seed_doi.get(p)) and seed_doi[p] not in cross for p in pmids)}
assert not any(missing.values()), f"lookups not done: {missing}"


def chase(ids):
    """Records returned by one round from these seed PMIDs: backward list and forward list."""
    back, fwd = [], []
    for p in ids:
        back += epmc[p] + (cross.get(seed_doi[p], []) if seed_doi.get(p) else [])
        fwd += citers[p]
    back = [(d, q, norm(t), y) for d, q, t, y in back]
    return back, fwd


def target_of(cd, i, doi):
    text = reviews[cd]["refs"][i]["text"]
    title = f.title_of(text)
    return doi, norm(title) if len(norm(title)) >= 20 else None, f.ref_parts(text)[1]


def hit_back(t, back):
    doi, title, year = t
    for d, _, text, y in back:
        if doi and d == doi:
            return True
        if title and title in text:
            y = re.match(r"(?:19|20)\d\d", str(y or ""))
            if not y or not year or abs(int(y.group()) - year) <= 1:
                return True
    return False


def hit_fwd(t, fwd):
    return bool(t[0]) and any(d == t[0] for d, _ in fwd)


ns = {"re": re}
src = open("code/04_analyse.py", encoding="utf-8").read()
exec(src[src.index("CONFERENCE ="):src.index("def boot")], ns)
ns["CONFERENCE"] = ns["CONFERENCE"].replace("suppl", r"suppl(?!ement(?:ary|ation|ed|s\b|ing))")
ns["TYPES"][1] = ("conference abstract", ns["CONFERENCE"])

found, kind, control, records = {}, {}, {}, []
for cd, m in seeds.items():
    back, fwd = chase(sorted({p for v in m.values() for p in v}))
    keys = {d or q or t[:60] for d, q, t, _ in back if d or q or t} | {d or q for d, q in fwd if d or q}
    records.append(len(keys))
    for label, st in status[cd].items():
        if st == "absent":
            ts = [target_of(cd, i, target[f"{cd}:{i}"]) for i in matches[cd][label]]
            found[(cd, label)] = (any(hit_back(t, back) for t in ts), any(hit_fwd(t, fwd) for t in ts))
            kind[(cd, label)] = ns["study_type"]([reviews[cd]["refs"][i]["text"] for i in matches[cd][label]])
    for label, own in m.items():  # positive control: leave the study's own seeds out
        others = sorted({p for l, v in m.items() if l != label for p in v} - set(own))
        if own and others:
            b, w = chase(others)
            doi = next((seed_doi[p] for p in own if seed_doi.get(p)), None)
            ts = [target_of(cd, i, doi) for i in matches[cd][label]]
            control.setdefault(cd, []).append(int(any(hit_back(t, b) or hit_fwd(t, w) for t in ts)))


def boot(by_review):
    s = np.array([sum(v) for v in by_review.values() if v], float)
    n = np.array([len(v) for v in by_review.values() if v], float)
    d = rng.integers(0, len(n), (2000, len(n)))
    lo, hi = np.percentile(s[d].sum(1) / n[d].sum(1), [2.5, 97.5])
    return {"n": int(n.sum()), "events": int(s.sum()), "share": round(float(s.sum() / n.sum()), 4),
            "ci95": [round(float(lo), 4), round(float(hi), 4)]}


coverage = boot({cd: [int(s in ("pubmed", "registry_only") or any(found.get((cd, l), ())))
                      for l, s in m.items() if s != "unresolved"] for cd, m in status.items()})
by = lambda test: boot({cd: [int(test(v)) for (c, _), v in found.items() if c == cd] for cd in seeds})
out = {"coverage": coverage, "criterion_met": bool(coverage["ci95"][0] >= 0.95),
       "missing_found": by(any), "found_backward": by(lambda v: v[0]), "found_forward": by(lambda v: v[1]),
       "positive_control": boot(control),
       "types": {t: {"missing": sum(v == t for v in kind.values()),
                     "found": sum(any(found[k]) for k, v in kind.items() if v == t)} for t in sorted(set(kind.values()))},
       "records_per_review": {"reviews": len(records), "median": float(np.median(records)),
                              "quartiles": [float(x) for x in np.percentile(records, [25, 75])]},
       "missing_in_reviews_without_seeds": sum(not any(seeds[c].values()) for c, _ in found)}
json.dump(out, open("results/chasing.json", "w"), indent=1)
print(json.dumps(out, indent=1))
