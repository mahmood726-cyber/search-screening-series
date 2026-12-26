"""Study 12a lookups (protocols/12a-citation-chasing.md). Resumable; one thread and one cache file per service."""
import html, http.client, importlib, json, os, re, threading, time, urllib.error, urllib.parse, urllib.request
from match import norm, ref_parts
from presence import load

title_of = importlib.import_module("03_lookup").title_of
same = importlib.import_module("04_lookup").same
pubmed = importlib.import_module("03_lookup").get
AGENT = {"User-Agent": "search-screening-study/1.0"}
DOI = re.compile(r"\b10\.\d{4,9}/[^\s\]\"<>]+")
CR = "https://api.crossref.org/works"
DIR = "data/study12a"


def clean_doi(d):
    return d.lower().rstrip(".;,)") if d else None


def text_doi(text, doi):
    return clean_doi(doi or next(iter(DOI.findall(text)), None))


def get(url, pause):
    for wait in (5, 30, 120, None):
        try:
            time.sleep(pause)
            return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=AGENT), timeout=120))
        except urllib.error.HTTPError as e:
            if e.code in (400, 404):
                return {}
            if wait is None:
                raise
            time.sleep(wait)
        except (OSError, http.client.HTTPException, ValueError):
            if wait is None:
                raise
            time.sleep(wait)


def plan():
    """Reviews with a missing study: seeds {cd: {label: [pmid]}} and the reference keys of every study."""
    reviews, status, _ = load()
    matches = json.load(open("data/matches.json", encoding="utf-8"))
    titled = {}
    for line in open("data/title_lookup.jsonl", encoding="utf-8"):
        r = json.loads(line)
        if r["pmid"]:
            titled[r["key"]] = str(r["pmid"])
    seeds = {}
    for cd, m in status.items():
        if "absent" not in m.values():
            continue
        seeds[cd] = {}
        for label, st in m.items():
            if st == "pubmed":
                ids = {reviews[cd]["refs"][i]["pmid"] or titled.get(f"{cd}:{i}") for i in matches[cd][label]}
                seeds[cd][label] = sorted(x for x in ids if x)
    return reviews, status, matches, seeds


def read(name):
    path = f"{DIR}/{name}.jsonl"
    out = {}
    if os.path.exists(path):
        for line in open(path, encoding="utf-8"):
            try:
                r = json.loads(line)
            except ValueError:  # half-written last line after a stop
                continue
            out[r["id"]] = r["v"]
    return out


def run(name, ids, fetch):
    done = read(name)
    todo = [i for i in ids if i not in done]
    print(name, "to do", len(todo), "of", len(ids), flush=True)
    failed = 0
    with open(f"{DIR}/{name}.jsonl", "a", encoding="utf-8") as out:
        out.write("\n")
        for n, i in enumerate(todo, 1):
            try:
                v = fetch(i)
            except Exception as e:  # left undone, so a rerun retries it
                failed += 1
                print(name, "failed", i, type(e).__name__, flush=True)
                continue
            out.write(json.dumps({"id": i, "v": v}) + "\n")
            out.flush()
            if n % 500 == 0:
                print(name, n, flush=True)
    print(name, "finished; failed", failed, flush=True)


def epmc_refs(pmid):
    res = get(f"https://www.ebi.ac.uk/europepmc/webservices/rest/MED/{pmid}/references?format=json&pageSize=1000", 0.2)
    return [[None, r.get("id") if r.get("source") == "MED" else None,
             f"{r.get('title', '')} {r.get('unstructuredInformation', '')}", r.get("pubYear")]
            for r in res.get("referenceList", {}).get("reference", [])]


def crossref_refs(doi):
    res = get(f"{CR}/{urllib.parse.quote(doi)}", 1.0)
    return [[clean_doi(r.get("DOI")), None,
             " ".join(r.get(k, "") for k in ("article-title", "volume-title", "unstructured")), r.get("year")]
            for r in res.get("message", {}).get("reference", [])]


def citers(pmid):
    res = get(f"https://api.opencitations.net/index/v2/citations/pmid:{pmid}", 0.4)
    out = []
    for r in res or []:
        ids = dict(x.split(":", 1) for x in r.get("citing", "").split() if ":" in x)
        out.append([clean_doi(ids.get("doi")), ids.get("pmid")])
    return out


def target_doi(key, reviews):
    cd, i = key.split(":")
    ref = reviews[cd]["refs"][int(i)]
    if text_doi(ref["text"], ref["doi"]):
        return text_doi(ref["text"], ref["doi"])
    title, year = title_of(ref["text"]), ref_parts(ref["text"])[1]
    if len(norm(title)) < 20 or not year:
        return None
    res = get(CR + "?" + urllib.parse.urlencode({"query.bibliographic": f"{title} {year}", "rows": 10,
                                                 "select": "DOI,title,issued"}), 1.0)
    for r in res.get("message", {}).get("items", []):
        found = (r.get("issued", {}).get("date-parts") or [[None]])[0][0]
        if same(" ".join(r.get("title") or []), found, title, year):
            return clean_doi(r.get("DOI"))
    return None


if __name__ == "__main__":
    os.makedirs(DIR, exist_ok=True)
    reviews, status, matches, seeds = plan()
    pmids = sorted({p for m in seeds.values() for v in m.values() for p in v})
    print("reviews", len(seeds), "seed PMIDs", len(pmids), flush=True)

    have = read("seed_doi")  # PubMed gives each seed's DOI, 200 at a time
    todo = [p for p in pmids if p not in have]
    with open(f"{DIR}/seed_doi.jsonl", "a", encoding="utf-8") as out:
        for i in range(0, len(todo), 200):
            res = pubmed("esummary.fcgi", db="pubmed", id=",".join(todo[i:i + 200]))["result"]
            for p in todo[i:i + 200]:
                ids = {a["idtype"]: a["value"] for a in res.get(p, {}).get("articleids", [])}
                out.write(json.dumps({"id": p, "v": clean_doi(ids.get("doi"))}) + "\n")
    dois = sorted({d for d in read("seed_doi").values() if d})
    absent = [f"{cd}:{i}" for cd, m in status.items() for l, s in m.items() if s == "absent" for i in matches[cd][l]]
    print("seed DOIs", len(dois), "target references", len(absent), flush=True)

    def crossref_thread():  # one thread for both Crossref jobs, so the rate limit holds
        run("target_doi", absent, lambda k: target_doi(k, reviews))
        run("crossref_refs", dois, crossref_refs)

    threads = [threading.Thread(target=run, args=("epmc_refs", pmids, epmc_refs)),
               threading.Thread(target=run, args=("citers", pmids, citers)),
               threading.Thread(target=crossref_thread)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    print("all finished", flush=True)
