"""Match study labels to references and report how many resolve. No coverage is computed here."""
import json
from match import match, label_parts

reviews = json.load(open("data/reviews.json", encoding="utf-8"))
out = {cd: match(r["labels"], r["refs"]) for cd, r in reviews.items() if r.get("refs")}
json.dump(out, open("data/matches.json", "w", encoding="utf-8"))
labels = sum(len(m) for m in out.values())
resolved = sum(bool(v) for m in out.values() for v in m.values())
unparsed = sum(label_parts(l) is None for m in out.values() for l in m)
shares = sorted(sum(bool(v) for v in m.values()) / len(m) for m in out.values() if m)
full = sum(s == 1 for s in shares)
report = {"reviews_fetched": len(reviews), "reviews_with_references": len(out), "study_labels": labels,
          "resolved": resolved, "resolved_share": round(resolved / labels, 4),
          "labels_without_surname_year": unparsed, "median_review_resolved_share": round(shares[len(shares) // 2], 4),
          "reviews_fully_resolved": full, "reviews_under_half_resolved": sum(s < 0.5 for s in shares)}
json.dump(report, open("results/matching.json", "w"), indent=1)
print(json.dumps(report, indent=1))
