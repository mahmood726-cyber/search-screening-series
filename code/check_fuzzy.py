"""Post hoc: looser search (first author + year + title words) on 200 random 'absent' studies."""
import json, random, re, sys, importlib.util, html
sys.path.insert(0, "code")
from presence import load
from match import ref_parts, norm
spec = importlib.util.spec_from_file_location("lk", "code/03_lookup.py")
lk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lk)

reviews, status, _ = load()
matches = json.load(open("data/matches.json", encoding="utf-8"))
cit = json.load(open("data/citmatch.json"))
absent = [(cd, l) for cd, m in status.items() for l, s in m.items()
          if s == "absent" and matches[cd][l] and not any(f"{cd}:{i}" in cit for i in matches[cd][l])]
random.seed(9)


def words(t):
    return {w for w in re.findall(r"[a-z0-9]{4,}", html.unescape(t).lower())}


hits, n = [], 0
for cd, label in random.sample(absent, 200):
    text = reviews[cd]["refs"][matches[cd][label][0]]["text"]
    title, year = lk.title_of(text), ref_parts(text)[1]
    w = words(title)
    if not year or len(w) < 3:
        continue
    n += 1
    surname = re.split(r"[,.]", text, maxsplit=1)[0].rsplit(" ", 1)[0]
    term = f"{surname}[au] AND {year - 1}:{year + 1}[dp] AND (" + " OR ".join(f"{x}[Title]" for x in sorted(w)[:20]) + ")"
    ids = lk.get("esearch.fcgi", db="pubmed", term=term, retmax=10)["esearchresult"].get("idlist", [])
    if not ids:
        continue
    res = lk.get("esummary.fcgi", db="pubmed", id=",".join(ids))["result"]
    scored = [(len(w & words(res[i]["title"])) / len(w | words(res[i]["title"])), res[i]["title"]) for i in ids if i in res]
    best = max(scored, default=(0, ""))
    if best[0] >= 0.5:
        hits.append({"overlap": round(best[0], 2), "reference_title": title, "pubmed_title": best[1]})
out = {"sampled": n, "likely_in_pubmed": len(hits), "share": round(len(hits) / n, 4), "eligible_absent": len(absent)}
json.dump(out, open("results/fuzzy_check.json", "w"), indent=1)
print(out)
for h in hits[:15]:
    print(h["overlap"], "|", h["reference_title"][:90], "||", h["pubmed_title"][:90])
