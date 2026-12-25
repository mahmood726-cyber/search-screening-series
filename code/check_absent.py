"""Post hoc checks of studies 2 and 3: a second PubMed route for 'absent' references, and the REML solver."""
import json, random, re, sys, time, urllib.parse, urllib.request
import numpy as np
sys.path.insert(0, "code")
from presence import load
from match import ref_parts

reviews, status, _ = load()
matches = json.load(open("data/matches.json", encoding="utf-8"))
absent = [(cd, l) for cd, m in status.items() for l, s in m.items() if s == "absent"]
refs = {f"{cd}:{i}": reviews[cd]["refs"][i]["text"] for cd, l in absent for i in matches[cd][l]}

# NCBI citation matcher: journal|year|volume|first page|author|key|
query = {}
for k, t in refs.items():
    m = re.search(r"[.?!]\s+([^.?!]+?)\.?\s+((?:19|20)\d\d)[^;]{0,12};\s*(\d+)[^:]{0,20}:\s*([A-Za-z]?\d+)", t)
    if m:
        query[k] = f"{m[1]}|{m[2]}|{m[3]}|{m[4]}||{k}|"
found, keys = {}, list(query)
key = open("../included-only-search/data/ncbi_api_key.txt").read().strip()
for i in range(0, len(keys), 100):
    body = urllib.parse.urlencode({"db": "pubmed", "retmode": "xml", "api_key": key,
                                   "bdata": "\r".join(query[k] for k in keys[i:i + 100])}).encode()
    text = urllib.request.urlopen("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/ecitmatch.cgi", body,
                                  timeout=180).read().decode()
    for line in re.split(r"[\r\n]+", text):
        p = line.split("|")
        if len(p) >= 7 and p[-1].strip().isdigit():
            found[p[5]] = p[-1].strip()
    time.sleep(0.5)

KINDS = [("conference or abstract", r"abstract|congress|conference|meeting|symposium|proceedings|suppl"),
         ("unpublished or personal", r"unpublished|personal communication|data only|submitted|in press"),
         ("registry entry", r"NCT\d{8}|ISRCTN|EUCTR|ACTRN|ChiCTR|UMIN|CTRI|IRCT|DRKS|NTR\d"),
         ("thesis, report or web", r"thesis|dissertation|report|http|www\.")]


def kind(label_refs):
    text = " ".join(label_refs)
    for name, pat in KINDS:
        if re.search(pat, text, re.I):
            return name
    return "journal-style or other"


groups = {}
for cd, l in absent:
    ks = [f"{cd}:{i}" for i in matches[cd][l]]
    g = kind([refs[k] for k in ks])
    groups.setdefault(g, [0, 0])
    groups[g][0] += 1
    groups[g][1] += any(k in found for k in ks)
out = {"absent_studies": len(absent), "references_with_parsable_citation": len(query),
       "found_by_citation_matcher": len(found),
       "studies_recovered": sum(v[1] for v in groups.values()),
       "absent_by_reference_type": {g: {"studies": a, "recovered": b} for g, (a, b) in groups.items()}}
json.dump(out, open("results/absent_check.json", "w"), indent=1)
json.dump(found, open("data/citmatch.json", "w"))
print(json.dumps(out, indent=1))
random.seed(5)
for cd, l in random.sample(absent, 12):
    print(l, "|", refs[f"{cd}:{matches[cd][l][0]}"][:170] if matches[cd][l] else "(no reference)")
