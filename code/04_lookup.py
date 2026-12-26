"""Study 4 lookups (protocols/04-missed-studies.md): Europe PMC and Crossref. Resumable."""
import html, http.client, importlib, json, os, random, re, time, urllib.error, urllib.parse, urllib.request
from match import norm, ref_parts
from presence import load

title_of = importlib.import_module("03_lookup").title_of
AGENT = {"User-Agent": "search-screening-study/1.0"}
EPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?"
CROSSREF = "https://api.crossref.org/works"
CACHE = "data/study4_lookup.jsonl"


def get(url):
    for wait in (5, 30, 120, None):
        try:
            time.sleep(1.1 if "crossref" in url else 0.2)
            return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=AGENT), timeout=60))
        except urllib.error.HTTPError as e:
            if e.code in (400, 404):
                return None
            if wait is None:
                raise
            time.sleep(wait)
        except (OSError, http.client.HTTPException, ValueError):
            if wait is None:
                raise
            time.sleep(wait)


def same(found_title, found_year, title, year):
    return bool(found_year) and abs(int(found_year) - year) <= 1 and norm(html.unescape(found_title)) == norm(title)


def in_epmc(title, year, doi):
    words = re.sub(r"[^\w\s-]", " ", title)
    terms = [w for w in words.split() if len(w.strip("-")) > 2]
    for query in (f'TITLE:"{words}"', " AND ".join(f'TITLE:"{w}"' for w in terms[:15])):
        if not query:
            continue
        res = get(EPMC + urllib.parse.urlencode({"query": query, "format": "json", "pageSize": 25}))
        for r in (res or {}).get("resultList", {}).get("result", []):
            if same(r.get("title", ""), r.get("pubYear"), title, year):
                return True
    return False


def in_crossref(title, year, doi):
    if doi and get(f"{CROSSREF}/{urllib.parse.quote(doi)}"):
        return True
    res = get(CROSSREF + "?" + urllib.parse.urlencode({"query.bibliographic": f"{title} {year}", "rows": 10, "select": "title,issued"}))
    for r in (res or {}).get("message", {}).get("items", []):
        found = (r.get("issued", {}).get("date-parts") or [[None]])[0][0]
        if same(" ".join(r.get("title") or []), found, title, year):
            return True
    return False


def wanted():
    """key -> (citation, doi): every reference of an absent study, then 200 control references with a PubMed ID."""
    reviews, status, _ = load()
    matches = json.load(open("data/matches.json", encoding="utf-8"))
    out = {}
    for cd, labels in status.items():
        for label, st in labels.items():
            if st == "absent":
                for i in matches[cd][label]:
                    out[f"{cd}:{i}"] = (reviews[cd]["refs"][i]["text"], reviews[cd]["refs"][i]["doi"])
    pool = sorted({f"{cd}:{i}" for cd, m in matches.items() for idx in m.values() for i in idx
                   if reviews[cd]["refs"][i]["pmid"]})
    for key in random.Random(20261226).sample(pool, 200):
        cd, i = key.split(":")
        out["control:" + key] = (reviews[cd]["refs"][int(i)]["text"], None)  # no DOI: test the title route
    return out


if __name__ == "__main__":
    todo = wanted()
    done = set()
    if os.path.exists(CACHE):
        done = {(r["key"], r["source"]) for r in map(json.loads, open(CACHE, encoding="utf-8"))}
    print("references", len(todo), "lookups done", len(done), flush=True)
    with open(CACHE, "a", encoding="utf-8") as out:
        for source, search in (("epmc", in_epmc), ("crossref", in_crossref)):  # the fast source first
            for n, (key, (text, doi)) in enumerate(todo.items()):
                if (key, source) in done:
                    continue
                title, year = title_of(text), ref_parts(text)[1]
                usable = bool(len(norm(title)) >= 20 and year)
                if key.startswith("control:"):
                    doi = None
                else:
                    doi = doi or next(iter(re.findall(r"\b10\.\d{4,9}/[^\s\]\"<>]+", text)), None)
                    doi = doi.rstrip(".;,)") if doi else None
                found = search(title, year, doi) if usable or (doi and source == "crossref") else False
                out.write(json.dumps({"key": key, "source": source, "found": found, "searched": usable}) + "\n")
                out.flush()
                if n % 200 == 0:
                    print(source, n, flush=True)
    print("finished", flush=True)
