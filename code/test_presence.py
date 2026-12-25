from presence import status

REFS = [{"text": "A B. Trial. J 2001;1:2. NCT00000001", "pmid": None}, {"text": "C D. T. J 2002;1:2.", "pmid": "5"}]


def test_status():
    assert status("A 2001", [1], REFS, set(), set()) == "pubmed"
    assert status("A 2001", [0], REFS, {0}, set()) == "pubmed"
    assert status("A 2001", [0], REFS, set(), {"NCT00000001"}) == "registry_only"
    assert status("A 2001", [0], REFS, set(), set()) == "absent"
    assert status("HPS", [], REFS, set(), set()) == "unresolved"
    assert status("NCT00000002", [], REFS, set(), {"NCT00000002"}) == "registry_only"
