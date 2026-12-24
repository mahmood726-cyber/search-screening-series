"""Fetch each review's PubMed record and keep study labels and reference lists (protocols/00-series.md)."""
import glob, http.client, json, os, re, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
import pyreadr

E = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"


KEY_FILE = os.environ.get("NCBI_KEY_FILE", "../included-only-search/data/ncbi_api_key.txt")


def post(url, **params):
    if os.path.exists(KEY_FILE):
        params["api_key"] = open(KEY_FILE).read().strip()
    body = urllib.parse.urlencode(params).encode()
    for wait in (2, 10, 30, None):
        try:
            return urllib.request.urlopen(url, body, timeout=180).read()
        except (OSError, http.client.HTTPException):
            if wait is None:
                raise
            time.sleep(wait)


reviews = {}  # CD number -> latest version
for path in sorted(glob.glob("../Pairwise70/data/*.rda")):
    d = next(iter(pyreadr.read_r(path).values()))
    m = re.search(r"10\.1002/14651858\.(CD\d+)(?:\.pub(\d+))?", " ".join(d["review_doi"].dropna().astype(str).head(1)))
    if not m:
        continue
    version = int(m.group(2) or 1)
    if m.group(1) not in reviews or version > reviews[m.group(1)]["version"]:
        reviews[m.group(1)] = {"doi": m.group(0), "version": version, "file": path,
                               "labels": sorted(set(d["Study"].dropna().astype(str)))}
print("reviews", len(reviews))

def save():
    with open("data/reviews.tmp", "w", encoding="utf-8") as f:
        json.dump(reviews, f)
    os.replace("data/reviews.tmp", "data/reviews.json")


if os.path.exists("data/reviews.json"):  # resume
    for cd, old in json.load(open("data/reviews.json", encoding="utf-8")).items():
        if "refs" in old and cd in reviews and reviews[cd]["doi"] == old["doi"]:
            reviews[cd].update(refs=old["refs"], title=old["title"])
cds = [c for c in reviews if "refs" not in reviews[c]]
print("to fetch", len(cds), flush=True)
for i in range(0, len(cds), 40):
    term = " OR ".join(f'"{reviews[c]["doi"]}"[doi]' for c in cds[i:i + 40])
    found = json.loads(post(E + "esearch.fcgi", db="pubmed", term=term, retmax=500, retmode="json"))
    ids = found["esearchresult"]["idlist"]
    time.sleep(0.5)
    if not ids:
        continue
    root = ET.fromstring(post(E + "efetch.fcgi", db="pubmed", id=",".join(ids), retmode="xml"))
    for art in root.findall("PubmedArticle"):
        doi = next((a.text for a in art.findall("PubmedData/ArticleIdList/ArticleId") if a.get("IdType") == "doi"), "")
        for cd in cds[i:i + 40]:
            if reviews[cd]["doi"].lower() == (doi or "").lower():
                refs = []
                for r in art.findall("PubmedData/ReferenceList//Reference"):
                    ids_ = {a.get("IdType"): a.text for a in r.findall("ArticleIdList/ArticleId")}
                    refs.append({"text": "".join(r.find("Citation").itertext()), "pmid": ids_.get("pubmed"),
                                 "doi": ids_.get("doi")})
                reviews[cd]["refs"] = refs
                reviews[cd]["title"] = "".join(art.find("MedlineCitation/Article/ArticleTitle").itertext())
    time.sleep(0.5)
    save()
    print(i + 40, sum("refs" in r for r in reviews.values()), flush=True)
save()
