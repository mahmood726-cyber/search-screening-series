"""Study 10 (protocols/10-linkage.md)."""
import csv, io, json, os, re, sys, time, zipfile, http.client, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
import numpy as np

AACT = os.environ.get("AACT_ZIP", os.path.expanduser("~/AACT/2026-12-17/aact_flat_4565.zip"))
NCT = re.compile(r"NCT\d{8}")
reviews = json.load(open("data/reviews.json", encoding="utf-8"))
matches = json.load(open("data/matches.json", encoding="utf-8"))

pairs = {}  # (nct, pmid) -> first review that gives it
for cd, labels in sorted(matches.items()):
    refs = reviews[cd]["refs"]
    for idx in labels.values():
        ncts = {n for i in idx for n in NCT.findall(refs[i]["text"].upper())}
        pmids = {refs[i]["pmid"] for i in idx if refs[i]["pmid"]}
        for n in ncts:
            for p in pmids:
                pairs.setdefault((n, p), cd)
pmids = sorted({p for _, p in pairs})
print("pairs", len(pairs), "publications", len(pmids), flush=True)

key = open(os.environ.get("NCBI_KEY_FILE", "../included-only-search/data/ncbi_api_key.txt")).read().strip()
in_pubmed, seen = {}, set()
for i in range(0, len(pmids), 100):
    body = urllib.parse.urlencode({"db": "pubmed", "id": ",".join(pmids[i:i + 100]), "retmode": "xml",
                                   "api_key": key}).encode()
    for wait in (2, 10, 60, None):
        try:
            time.sleep(0.5)
            xml = urllib.request.urlopen("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi", body,
                                         timeout=180).read()
            root = ET.fromstring(xml)
            break
        except (OSError, http.client.HTTPException, ET.ParseError):
            if wait is None:
                raise
            time.sleep(wait)
    for art in root.findall("PubmedArticle"):
        p = art.findtext("MedlineCitation/PMID")
        seen.add(p)
        parts = [a.text or "" for a in art.findall(".//DataBank//AccessionNumber")]
        parts += ["".join(a.itertext()) for a in art.findall(".//Abstract/AbstractText")]
        in_pubmed[p] = set(NCT.findall(" ".join(parts).upper()))

wanted, linked = set(pmids), set()
csv.field_size_limit(10 ** 9)
with zipfile.ZipFile(AACT) as z, z.open("study_references.txt") as f:
    for row in csv.DictReader(io.TextIOWrapper(f, "utf-8"), delimiter="|"):
        if row["pmid"] in wanted:
            linked.add((row["nct_id"], row["pmid"]))

keys = sorted(pairs)
flags = np.array([[n in in_pubmed.get(p, ()), (n, p) in linked] for n, p in keys])
flags = np.column_stack([flags, flags.any(axis=1)])
groups = {}
for row, k in enumerate(keys):
    groups.setdefault(pairs[k], []).append(row)
sums = np.array([flags[r].sum(axis=0) for r in groups.values()])
ns = np.array([len(r) for r in groups.values()])
rng = np.random.default_rng(20261224)
draws = rng.integers(0, len(ns), (2000, len(ns)))
boot = sums[draws].sum(axis=1) / ns[draws].sum(axis=1)[:, None]
result = {"pairs": len(keys), "reviews": len(ns), "publications": len(pmids), "publications_not_returned": len(wanted - seen)}
for j, name in enumerate(["pubmed_record", "registry_reference_table", "either"]):
    result[name] = {"recovered": int(flags[:, j].sum()), "share": round(float(flags[:, j].mean()), 4),
                    "ci95": [round(float(x), 4) for x in np.percentile(boot[:, j], [2.5, 97.5])]}
result["criterion_lower_bound_at_least_0.90"] = bool(result["either"]["ci95"][0] >= 0.90)
json.dump(result, open("results/linkage.json", "w"), indent=1)
print(json.dumps(result, indent=1))
