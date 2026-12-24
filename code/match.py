"""Study label to reference matching, as frozen in protocols/00-series.md."""
import re, unicodedata


def norm(s):
    s = unicodedata.normalize("NFKD", s)
    return re.sub(r"[^a-z0-9]", "", "".join(c for c in s if not unicodedata.combining(c)).lower())


def label_parts(label):
    m = re.match(r"^\s*(.+?)[\s,]+((?:19|20)\d\d)\s*([a-z])?\b", label)
    return (norm(m.group(1)), int(m.group(2)), m.group(3) or "") if m else None


def ref_parts(text):
    """(first author's surname, publication year); None where not readable."""
    first = re.split(r"[,.]", text, maxsplit=1)[0]
    surname = norm(re.sub(r"(\s+[A-Z][A-Z\-]{0,4})+$", "", first.strip()))
    years = re.findall(r"\b((?:19|20)\d\d)(?=(?:\s+[A-Z][a-z]{2}[^;:.]{0,12})?\s*[;:(])", text)
    if not years:
        years = re.findall(r"\b((?:19|20)\d\d)\b", text)
    return surname, int(years[-1]) if years else None


def match(labels, refs):
    """label -> list of reference indexes; empty list means unresolved."""
    index = {}
    for i, r in enumerate(refs):
        index.setdefault(ref_parts(r["text"]), []).append(i)
    out, lettered = {}, {}
    for label in labels:
        p = label_parts(label)
        out[label] = index.get((p[0], p[1]), []) if p else []
        if p and p[2]:
            lettered.setdefault((p[0], p[1]), []).append(label)
    for group in lettered.values():  # 2001a and 2001b cannot share references
        if len(group) > 1:
            for label in group:
                out[label] = []
    return out
