"""Study 10 v2 (protocols/10-linkage-v2.md): build pairs and the blinded check sheet. No route is looked at here."""
import csv, io, json, os, random, re, zipfile

NCT = re.compile(r"NCT\d{8}")


def build(reviews, matches):
    """(v1 pairs, added pairs): {(nct, pmid): (review, entry index, publication index)}."""
    old, new = {}, {}
    for cd, labels in sorted(matches.items()):
        refs = reviews[cd]["refs"]
        owner = {i: l for l, idx in labels.items() for i in idx}
        named = [set(NCT.findall(r["text"].upper())) for r in refs]
        for idx in labels.values():
            for n in {n for i in idx for n in named[i]}:
                for i in idx:
                    if refs[i]["pmid"]:
                        old.setdefault((n, refs[i]["pmid"]), (cd, i, i))
        for i in range(1, len(refs)):
            if i in owner or len(named[i]) != 1 or i - 1 not in owner:
                continue
            if i + 1 < len(refs) and i + 1 not in owner and named[i + 1]:
                continue
            for j in labels[owner[i - 1]]:
                if refs[j]["pmid"]:
                    new.setdefault((next(iter(named[i])), refs[j]["pmid"]), (cd, i, j))
    return old, {k: v for k, v in new.items() if k not in old}


if __name__ == "__main__":
    reviews = json.load(open("data/reviews.json", encoding="utf-8"))
    old, new = build(reviews, json.load(open("data/matches.json", encoding="utf-8")))
    print("v1 pairs", len(old), "added pairs", len(new), "reviews", len({v[0] for v in new.values()}))
    sample = random.Random(20261226).sample(sorted(new), 100)
    wanted = {n for n, _ in sample}
    path = os.environ.get("AACT_ZIP", os.path.expanduser("~/AACT/2026-12-17/aact_flat_4565.zip"))
    csv.field_size_limit(10 ** 9)
    with zipfile.ZipFile(path) as z, z.open("studies.txt") as f:
        titles = {r["nct_id"]: r["official_title"] or r["brief_title"]
                  for r in csv.DictReader(io.TextIOWrapper(f, "utf-8"), delimiter="|") if r["nct_id"] in wanted}
    with open("results/private/study10_check.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["item", "nct", "pmid", "registry_title", "entry_in_reference_list", "publication", "judgement"])
        for k, (n, p) in enumerate(sample, 1):
            cd, i, j = new[(n, p)]
            w.writerow([k, n, p, titles.get(n, ""), reviews[cd]["refs"][i]["text"], reviews[cd]["refs"][j]["text"], ""])
