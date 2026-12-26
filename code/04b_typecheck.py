"""Study 4: AI reading of the 60 sampled reference types, and the size of the 'supplement' rule fault."""
import csv, json, re
from presence import load

# item -> type from reading; every other item agrees with the rule. None = cannot tell from the citation.
READ = {4: "conference abstract", 8: "unpublished or personal", 12: "other trial registry", 14: "other trial registry",
        29: "journal article", 39: "other trial registry", 7: None, 45: None, 46: None}

PATH = "results/private/study4_type_check.csv"
rows = list(csv.DictReader(open(PATH, encoding="utf-8-sig")))
src = open("code/04_analyse.py", encoding="utf-8").read()
ns = {"re": re}
exec(src[src.index("CONFERENCE ="):src.index("def boot")], ns)
for r in rows:
    rule = ns["study_type"](r["citations"].split(" || "))
    r["type_from_reading"] = READ.get(int(r["item"]), rule) or "cannot tell"
with open(PATH, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, rows[0].keys())
    w.writeheader()
    w.writerows(rows)

reviews, status, _ = load()
matches = json.load(open("data/matches.json", encoding="utf-8"))
texts = [[reviews[cd]["refs"][i]["text"] for i in matches[cd][l]]
         for cd, m in status.items() for l, s in m.items() if s == "absent"]
before = [ns["study_type"](t) for t in texts]
ns["CONFERENCE"] = ns["CONFERENCE"].replace("suppl", r"suppl(?!ement(?:ary|ation|ed|s\b|ing))")
ns["TYPES"][1] = ("conference abstract", ns["CONFERENCE"])
after = [ns["study_type"](t) for t in texts]
judged = [r for r in rows if r["type_from_reading"] != "cannot tell"]
wrong = [n for n, t in READ.items() if t]
out = {"sampled": len(rows), "judgeable": len(judged), "agree": len(judged) - len(wrong),
       "read_by": "AI; not checked by a person",
       "conference_abstracts_as_frozen": before.count("conference abstract"),
       "conference_abstracts_with_fault_fixed": after.count("conference abstract")}
json.dump(out, open("results/missed_type_check.json", "w"), indent=1)
print(out)
