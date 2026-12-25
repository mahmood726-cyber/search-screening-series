"""Blinded sheet for a person to check matching: 200 resolved and 100 unresolved study names, shuffled."""
import csv, json, random

reviews = json.load(open("data/reviews.json", encoding="utf-8"))
matches = json.load(open("data/matches.json", encoding="utf-8"))
items = [(cd, l, v) for cd, m in matches.items() for l, v in m.items()]
random.seed(20261224)
pick = random.sample([x for x in items if x[2]], 200) + random.sample([x for x in items if not x[2]], 100)
random.shuffle(pick)
with open("results/private/matching_check.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["review_doi", "study_name", "matched_references", "match_correct_yes_no", "missed_reference_yes_no"])
    for cd, label, idx in pick:
        text = " || ".join(reviews[cd]["refs"][i]["text"] for i in idx) or "(none)"
        text = "'" + text if text[:1] in "=+@-" else text
        w.writerow([reviews[cd]["doi"], label, text, "", ""])
print("rows", len(pick))
