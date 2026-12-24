from match import label_parts, ref_parts, match

REF = "Aronow WS. Treating hypertension in older people. Maturitas 2015;80:31-6."


def test_ref_parts():
    assert ref_parts(REF) == ("aronow", 2015)
    assert ref_parts("van der Berg AB, Li C. Trial of 2000 adults. Lancet 1998 Mar 3;1:2.") == ("vanderberg", 1998)


def test_label_parts():
    assert label_parts("Carter 1970") == ("carter", 1970, "")
    assert label_parts("Müller 2001b") == ("muller", 2001, "b")
    assert label_parts("HYVET") is None


def test_lettered_labels_unresolved():
    assert match(["Aronow 2015a", "Aronow 2015b"], [{"text": REF}]) == {"Aronow 2015a": [], "Aronow 2015b": []}
    assert match(["Aronow 2015"], [{"text": REF}]) == {"Aronow 2015": [0]}


def test_spaced_initials_and_space_before_comma():
    assert ref_parts("Byrd J C, Ruppert AS. CLL. Blood 2018;1:2.") == ("byrd", 2018)
    assert ref_parts("Jibaja-Weiss M , Volk R . Education. Patient Educ Couns 2011;1:2.") == ("jibajaweiss", 2011)
