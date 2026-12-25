"""Positive control for 03_lookup.find: records with a known PubMed ID, searched by title alone."""
import json, random, sys
sys.path.insert(0, "code")
import importlib.util
spec = importlib.util.spec_from_file_location("lk", "code/03_lookup.py")
lk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lk)

R = json.load(open("data/reviews.json", encoding="utf-8"))
M = json.load(open("data/matches.json", encoding="utf-8"))
known = [R[c]["refs"][i] for c, m in M.items() for v in m.values() for i in v if R[c]["refs"][i]["pmid"]]
random.seed(int(sys.argv[1]))
ok = n = 0
for r in random.sample(known, 200):
    t, y = lk.title_of(r["text"]), lk.ref_parts(r["text"])[1]
    if y and len(lk.norm(t)) >= 20:
        n += 1
        ok += lk.find(t, y) == r["pmid"]
out = {"seed": int(sys.argv[1]), "searchable": n, "recovered": ok, "share": round(ok / n, 4)}
print(out)
json.dump(out, open("results/title_search_control.json", "w"))
