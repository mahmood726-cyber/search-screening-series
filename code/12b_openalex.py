"""Study 12b lookups (protocols/12b-openalex.md). Resumable; stops cleanly when the daily budget is used up.

Key: environment variable OPENALEX_API_KEY, or data/openalex_api_key.txt (not committed).
"""
import importlib, json, os, pathlib, re, sys, time, urllib.error, urllib.parse, urllib.request
from match import norm, ref_parts

s4 = importlib.import_module("04_lookup")
API = "https://api.openalex.org/works"
CACHE = "data/study12b_lookup.jsonl"


def api_key():
    path = pathlib.Path("data/openalex_api_key.txt")
    key = os.environ.get("OPENALEX_API_KEY") or (path.read_text().strip() if path.exists() else "")
    if not key:
        sys.exit("No OpenAlex key: set OPENALEX_API_KEY or write data/openalex_api_key.txt")
    return key


def get(path, params, key):
    """Parsed JSON, or None for 400/404. Never prints the URL, which holds the key."""
    url = API + path + "?" + urllib.parse.urlencode({**params, "api_key": key})
    for wait in (5, 30, 120, None):
        try:
            time.sleep(0.15)
            return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=s4.AGENT), timeout=60))
        except urllib.error.HTTPError as e:
            if e.code in (400, 404):
                return None
            if e.code in (401, 403):
                sys.exit(f"OpenAlex refused the key (HTTP {e.code})")
            if e.code == 429 and e.headers.get("X-RateLimit-Remaining") == "0":
                sys.exit("Daily budget used up; run again after it resets")
            if wait is None:
                sys.exit(f"OpenAlex kept failing (HTTP {e.code}); run again later")
            time.sleep(wait)
        except (OSError, ValueError):
            if wait is None:
                sys.exit("OpenAlex could not be reached; run again later")
            time.sleep(wait)


def found(title, year, doi, usable, key):
    if doi and get("/doi:" + urllib.parse.quote(doi), {"select": "id"}, key):
        return True
    if not usable:
        return False
    words = " ".join(re.sub(r"[^\w\s]", " ", title).split())
    res = get("", {"filter": "title.search:" + words, "select": "title,publication_year", "per-page": 25}, key)
    return any(s4.same(r.get("title") or "", r.get("publication_year"), title, year)
               for r in (res or {}).get("results", []))


if __name__ == "__main__":
    key = api_key()
    todo = s4.wanted()
    elsewhere = {r["key"] for r in map(json.loads, open(s4.CACHE, encoding="utf-8")) if r["found"]}
    order = sorted(todo, key=lambda k: (not k.startswith("control:"), k in elsewhere))  # controls, then still-missing
    done = set()
    if os.path.exists(CACHE):
        done = {json.loads(line)["key"] for line in open(CACHE, encoding="utf-8")}
    print("references", len(todo), "done", len(done), flush=True)
    with open(CACHE, "a", encoding="utf-8") as out:
        for n, k in enumerate(k for k in order if k not in done):
            text, doi = todo[k]
            title, year = s4.title_of(text), ref_parts(text)[1]
            if k.startswith("control:"):
                doi = None
            else:
                doi = doi or next(iter(re.findall(r"\b10\.\d{4,9}/[^\s\]\"<>]+", text)), None)
                doi = doi.rstrip(".;,)") if doi else None
            usable = bool(len(norm(title)) >= 20 and year)
            row = {"key": k, "found": found(title, year, doi, usable, key), "searched": usable}
            out.write(json.dumps(row) + "\n")
            out.flush()
            if n % 100 == 0:
                print(n, flush=True)
    print("finished", flush=True)
