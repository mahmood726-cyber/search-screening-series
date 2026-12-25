"""Study 2 lookups (protocols/02-coverage.md): PubMed title search for references without an ID. Resumable.
Run in the foreground during NCBI off-peak hours (9 PM to 5 AM US Eastern, or weekends)."""
import html, json, os, re, sys, time, urllib.parse, urllib.request, http.client
from match import norm, ref_parts

E = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
CACHE = "data/title_lookup.jsonl"


def get(tool, **params):
    key = open(os.environ.get("NCBI_KEY_FILE", "../included-only-search/data/ncbi_api_key.txt")).read().strip()
    body = urllib.parse.urlencode(dict(params, api_key=key, retmode="json")).encode()
    for wait in (2, 10, 60, None):
        try:
            time.sleep(0.15)
            return json.loads(urllib.request.urlopen(E + tool, body, timeout=60).read(), strict=False)
        except (OSError, http.client.HTTPException, ValueError):
            if wait is None:
                raise
            time.sleep(wait)


def title_of(citation):
    """Vancouver style: authors. title. journal ..."""
    parts = re.split(r"(?<=[.?!])\s+", citation)
    return parts[1].rstrip(".") if len(parts) > 1 else ""


STOP = set("a an and are as at be by for from in into is it its of on or that the their this to was were with versus vs".split())


def queries(title):
    words = re.sub(r"[^\w\s-]", " ", title)
    yield f"{words}[Title]"
    terms = [w.strip("-") for w in words.split() if len(w.strip("-")) > 2 and w.lower() not in STOP]
    if terms:  # any word order; acceptance still needs the same normalised title
        yield " AND ".join(f"{w}[Title]" for w in terms[:15])


def find(title, year):
    for term in queries(title):
        ids = get("esearch.fcgi", db="pubmed", term=term, retmax=20)["esearchresult"].get("idlist", [])
        if not ids:
            continue
        res = get("esummary.fcgi", db="pubmed", id=",".join(ids))["result"]
        for i in ids:
            r = res.get(i, {})
            found = re.match(r"\d{4}", r.get("pubdate", ""))
            if norm(html.unescape(r.get("title", ""))) == norm(title) and found and abs(int(found[0]) - year) <= 1:
                return i
    return None


def wanted():
    reviews = json.load(open("data/reviews.json", encoding="utf-8"))
    matches = json.load(open("data/matches.json", encoding="utf-8"))
    for cd, labels in matches.items():
        refs = reviews[cd]["refs"]
        for idx in labels.values():
            if idx and not any(refs[i]["pmid"] for i in idx):
                for i in idx:
                    yield f"{cd}:{i}", refs[i]["text"]


if __name__ == "__main__":
    todo = dict(wanted())
    done = set()
    if os.path.exists(CACHE):
        done = {json.loads(line)["key"] for line in open(CACHE, encoding="utf-8")}
    print("references to look up", len(todo), "done", len(done), flush=True)
    if "--count" in sys.argv:
        sys.exit()
    with open(CACHE, "a", encoding="utf-8") as out:
        for key, text in todo.items():
            if key in done:
                continue
            title, year = title_of(text), ref_parts(text)[1]
            usable = bool(len(norm(title)) >= 20 and year)
            out.write(json.dumps({"key": key, "pmid": find(title, year) if usable else None, "searched": usable}) + "\n")
            out.flush()
    print("finished", flush=True)
