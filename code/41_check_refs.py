"""Check every reference DOI of the merged manuscript against Crossref (title, year, first author)."""
import json, re, time, urllib.parse, urllib.request
from match import norm

body = open("papers/flagship-free-sources.md", encoding="utf-8").read().split("## References")[1]
for line in re.findall(r"^\d+\. .*$", body, re.M):
    doi = line.split("doi:")[1].strip()
    req = urllib.request.Request("https://api.crossref.org/works/" + urllib.parse.quote(doi),
                                 headers={"User-Agent": "search-screening-study/1.0"})
    w = json.load(urllib.request.urlopen(req, timeout=60))["message"]
    title = norm(w["title"][0]) in norm(line)
    author = norm(w["author"][0]["family"]) in norm(line)
    year = any(str((w.get(k, {}).get("date-parts") or [[0]])[0][0]) in line
               for k in ("issued", "published-print", "published-online"))
    print(line.split(".")[0], doi, "title", title, "author", author, "year", year)
    time.sleep(1.1)
