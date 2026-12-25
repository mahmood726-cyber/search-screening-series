"""Study 6: draw 600 (study, outcome) pairs with numbers and a PubMed abstract (seed fixed)."""
import json, os, random, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
import pyreadr

reviews = json.load(open("data/reviews.json", encoding="utf-8"))
matches = json.load(open("data/matches.json", encoding="utf-8"))
NUM = ["Experimental.cases", "Experimental.mean", "GIV.Mean"]
pairs = []
for cd in sorted(matches):
    d = next(iter(pyreadr.read_r(reviews[cd]["file"]).values()))
    d = d[d[[c for c in NUM if c in d.columns]].notna().any(axis=1)]
    for study, outcome in sorted(set(zip(d["Study"].astype(str), d["Analysis.name"].astype(str)))):
        pm = [reviews[cd]["refs"][i]["pmid"] for i in matches[cd].get(study, []) if reviews[cd]["refs"][i]["pmid"]]
        if pm:
            pairs.append((cd, study, outcome, sorted(set(pm))))
random.seed(20261224)
random.shuffle(pairs)

key = open("../included-only-search/data/ncbi_api_key.txt").read().strip()
abstracts, chosen, pos = {}, [], 0
while len(chosen) < 600:
    block, pos = pairs[pos:pos + 150], pos + 150
    ids = sorted({p for x in block for p in x[3]} - set(abstracts))
    for i in range(0, len(ids), 150):
        body = urllib.parse.urlencode({"db": "pubmed", "id": ",".join(ids[i:i + 150]), "retmode": "xml",
                                       "api_key": key}).encode()
        root = ET.fromstring(urllib.request.urlopen(
            "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi", body, timeout=180).read())
        for art in root.findall("PubmedArticle"):
            text = " ".join(((a.get("Label") + ": ") if a.get("Label") else "") + "".join(a.itertext())
                            for a in art.findall(".//Abstract/AbstractText"))
            abstracts[art.findtext("MedlineCitation/PMID")] = text
        for p in ids[i:i + 150]:
            abstracts.setdefault(p, "")
        time.sleep(0.4)
    for cd, study, outcome, pm in block:
        texts = [abstracts[p] for p in pm if abstracts[p]]
        if texts and len(chosen) < 600:
            chosen.append({"id": len(chosen) + 1, "review": cd, "review_title": reviews[cd]["title"], "study": study,
                           "outcome": outcome, "abstracts": texts})
os.makedirs("data/study6", exist_ok=True)
json.dump(chosen, open("data/study6/sample.json", "w", encoding="utf-8"))
for b in range(6):
    with open(f"data/study6/batch{b + 1}.txt", "w", encoding="utf-8") as f:
        for x in chosen[b * 100:(b + 1) * 100]:
            f.write(f"=== ITEM {x['id']}\nREVIEW: {x['review_title']}\nOUTCOME: {x['outcome']}\n")
            f.writelines(f"ABSTRACT {n + 1}: {t}\n" for n, t in enumerate(x["abstracts"]))
print("eligible pairs", len(pairs), "sampled", len(chosen), "pairs screened for abstracts", pos)
