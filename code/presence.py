"""Status of each study (protocols/02-coverage.md and AMENDMENTS.md)."""
import csv, io, json, os, re, zipfile

NCT = re.compile(r"NCT\d{8}")
CARDIO = re.compile(r"heart|cardi|coronary|myocardial|angina|hypertens|blood pressure|stroke|atrial|arrhythm|"
                    r"vascular|arter|aneurysm|thrombo|embol|lipid|cholesterol|statin", re.I)


def status(label, idx, refs, titles_found, registry):
    """'pubmed', 'registry_only', 'absent' or 'unresolved'; titles_found holds reference indexes."""
    if any(refs[i]["pmid"] or i in titles_found for i in idx):
        return "pubmed"
    named = set(NCT.findall(label.upper()))
    for i in idx:
        named |= set(NCT.findall(refs[i]["text"].upper()))
    if named & registry:
        return "registry_only"
    if not idx and not NCT.search(label.upper()):
        return "unresolved"
    return "absent"


def load():
    reviews = json.load(open("data/reviews.json", encoding="utf-8"))
    matches = json.load(open("data/matches.json", encoding="utf-8"))
    found = {}
    for line in open("data/title_lookup.jsonl", encoding="utf-8"):
        r = json.loads(line)
        if r["pmid"]:
            cd, i = r["key"].split(":")
            found.setdefault(cd, set()).add(int(i))
    path = os.environ.get("AACT_ZIP", os.path.expanduser("~/AACT/2026-12-17/aact_flat_4565.zip"))
    csv.field_size_limit(10 ** 9)
    with zipfile.ZipFile(path) as z, z.open("studies.txt") as f:
        registry = {row["nct_id"] for row in csv.DictReader(io.TextIOWrapper(f, "utf-8"), delimiter="|")}
    out = {cd: {l: status(l, idx, reviews[cd]["refs"], found.get(cd, set()), registry) for l, idx in m.items()}
           for cd, m in matches.items()}
    return reviews, out, len(registry)
