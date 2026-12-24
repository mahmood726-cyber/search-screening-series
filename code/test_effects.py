import numpy as np
from effects import binary, continuous, identify


def row(a, n1, c, n2, mean):
    return {"Experimental.cases": a, "Experimental.N": n1, "Control.cases": c, "Control.N": n2, "Mean": mean}


def test_identifies_ratio_measures():
    assert identify([row(10, 100, 20, 100, 0.5)])[0] == "RR"
    assert identify([row(10, 100, 20, 100, (10 * 80) / (90 * 20))])[0] == "OR"
    assert identify([row(10, 100, 20, 100, -0.1)])[0] == "RD"


def test_double_zero_and_bad_counts_not_estimable():
    assert binary(0, 50, 0, 50, "RR") is None
    assert binary(60, 50, 1, 50, "RR") is None


def test_continuous():
    assert np.isclose(continuous(5, 2, 40, 3, 2, 40, "MD")[0], 2)
    assert 0.98 < continuous(5, 2, 40, 3, 2, 40, "SMD")[0] < 1.0


def test_unreproducible_is_rejected():
    assert identify([row(10, 100, 20, 100, 7.0)]) == (None, None)
