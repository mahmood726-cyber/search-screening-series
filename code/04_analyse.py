"""Study 4 (protocols/04-missed-studies.md). Writes results/missed.json and a blinded type-check sheet."""
import csv, json, random, re
import numpy as np
import pyreadr
from match import label_parts
from presence import load

reviews, status, _ = load()
matches = json.load(open("data/matches.json", encoding="utf-8"))
rng = np.random.default_rng(20261226)
SOURCES = ("epmc", "crossref")

found = {(r["key"], r["source"]): r["found"] for r in map(json.loads, open("data/study4_lookup.jsonl", encoding="utf-8"))}

CONFERENCE = r"abstract|congress|conference|meeting|symposium|proceedings|suppl"
TYPES = [("journal article", None),
         ("conference abstract", CONFERENCE),
         ("thesis or dissertation", r"thesis|dissertation"),
         ("report, book or web page", r"report|https?:|www\.|edition|University Press|Publishing"),
         ("other trial registry", r"ISRCTN|EudraCT|EUCTR|ACTRN|ChiCTR|UMIN|CTRI|IRCT|DRKS|NTR\d"),
         ("unpublished or personal", r"unpublished|personal communication")]
VOLUME_PAGE = re.compile(r"(?:19|20)\d\d[^;]{0,12};\s*\d+[^:]{0,20}:\s*[A-Za-z]?\d+")


def study_type(texts):
    if any(VOLUME_PAGE.search(t) and not re.search(CONFERENCE, t, re.I) for t in texts):
        return "journal article"
    for name, pattern in TYPES[1:]:
        if any(re.search(pattern, t, re.I) for t in texts):
            return name
    return "other"


def boot(by_review):
    s = np.array([sum(v) for v in by_review.values() if v], float)
    n = np.array([len(v) for v in by_review.values() if v], float)
    d = rng.integers(0, len(n), (2000, len(n)))
    lo, hi = np.percentile(s[d].sum(1) / n[d].sum(1), [2.5, 97.5])
    return {"n": int(n.sum()), "events": int(s.sum()), "share": round(float(s.sum() / n.sum()), 4),
            "ci95": [round(float(lo), 4), round(float(hi), 4)]}


absent = {(cd, l): [f"{cd}:{i}" for i in matches[cd][l]] for cd, m in status.items() for l, s in m.items() if s == "absent"}
refs = {k: reviews[k.split(":")[0]]["refs"][int(k.split(":")[1])]["text"] for keys in absent.values() for k in keys}
missing = [(k, s) for k in refs for s in SOURCES if (k, s) not in found]
assert not missing, f"{len(missing)} lookups not yet done"
held = {(study, s): any(found[(k, s)] for k in keys) for study, keys in absent.items() for s in SOURCES}
kind = {study: study_type([refs[k] for k in keys]) for study, keys in absent.items()}

out = {"absent_studies": len(absent), "absent_without_reference": sum(not v for v in absent.values())}
for name, sources in (("epmc", ("epmc",)), ("crossref", ("crossref",)), ("both", SOURCES)):
    cover = {cd: [int(s in ("pubmed", "registry_only") or (s == "absent" and any(held[((cd, l), x)] for x in sources)))
                  for l, s in m.items() if s != "unresolved"] for cd, m in status.items()}
    c = boot(cover)
    control = [k for k, s in found if s == "epmc" and k.startswith("control:")]
    out[name] = {"coverage": c, "gap_closed": bool(c["ci95"][0] >= 0.95),
                 "absent_studies_held": sum(any(held[(a, x)] for x in sources) for a in absent),
                 "positive_control": {"n": len(control), "found": sum(any(found[(k, x)] for x in sources) for k in control)}}

out["types"] = {t: {"studies": sum(v == t for v in kind.values()),
                    **{s: sum(held[(a, s)] for a, v in kind.items() if v == t) for s in SOURCES},
                    "either": sum(any(held[(a, s)] for s in SOURCES) for a, v in kind.items() if v == t)}
                for t in [n for n, _ in TYPES] + ["other"]}

# size: absent against present studies of the same review
ratios, smaller = [], {}
for cd, m in status.items():
    if "absent" not in m.values():
        continue
    data = next(iter(pyreadr.read_r(reviews[cd]["file"]).values()))
    total = (data["Experimental.N"].fillna(0) + data["Control.N"].fillna(0)).groupby(data["Study"].astype(str)).max()
    size = {st: [float(total[l]) for l, s in m.items() if s in keep and total.get(l, 0) > 0]
            for st, keep in (("absent", ("absent",)), ("present", ("pubmed", "registry_only")))}
    if size["absent"] and size["present"]:
        middle = float(np.median(size["present"]))
        ratios.append(float(np.median(size["absent"])) / middle)
        smaller[cd] = [int(x < middle) for x in size["absent"]]
r = np.array(ratios)
medians = np.median(r[rng.integers(0, len(r), (2000, len(r)))], axis=1)
out["size"] = {"reviews": len(r), "median_ratio_absent_to_present": round(float(np.median(r)), 3),
               "ci95": [round(float(x), 3) for x in np.percentile(medians, [2.5, 97.5])],
               "absent_smaller_than_review_median_present": boot(smaller)}


def decade(label):
    p = label_parts(label)
    return f"{p[1] // 10 * 10}s" if p else "none"


out["decade"] = {d: {"absent": sum(decade(l) == d for _, l in absent),
                     "resolved": sum(decade(l) == d for m in status.values() for l, s in m.items() if s != "unresolved")}
                 for d in sorted({decade(l) for _, l in absent})}
json.dump(out, open("results/missed.json", "w"), indent=1)
print(json.dumps(out, indent=1))

with open("results/private/study4_type_check.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["item", "review", "study", "citations", "type_from_reading"])
    for n, (cd, l) in enumerate(random.Random(20261226).sample(sorted(absent), 60), 1):
        w.writerow([n, cd, l, " || ".join(refs[k] for k in absent[(cd, l)]), ""])
