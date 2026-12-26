"""Study 10 v2 accuracy check: AI judgements of the 100 added pairs, and the prespecified gate."""
import csv, json

DIFFERENT = {2, 6, 13, 15, 16, 20, 24, 25, 29, 35, 44, 45, 51, 53, 54, 57, 59, 65, 66, 67, 69, 83, 85, 87, 90}
CANNOT_TELL = {7, 32, 33, 38, 41, 52, 78, 92}
path = "results/private/study10_check.csv"
rows = list(csv.DictReader(open(path, encoding="utf-8-sig")))
for r in rows:
    k = int(r["item"])
    r["judgement"] = "different" if k in DIFFERENT else "cannot tell" if k in CANNOT_TELL else "same study"
with open(path, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, rows[0].keys())
    w.writeheader()
    w.writerows(rows)
same = sum(r["judgement"] == "same study" for r in rows)
judged = sum(r["judgement"] != "cannot tell" for r in rows)
out = {"added_pairs": 734, "v1_pairs": 52, "sampled": len(rows), "same_study": same, "different": len(DIFFERENT),
       "cannot_tell": len(CANNOT_TELL), "share_same_of_judgeable": round(same / judged, 4), "gate": 0.90,
       "gate_passed": same / judged >= 0.90, "reader": "AI, one reading, titles and citations"}
json.dump(out, open("results/linkage_v2_check.json", "w"), indent=1)
print(out)
