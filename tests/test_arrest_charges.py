import numpy as np

from arrest_charges.charges import classify_charge_level, split_charges


def test_split_charges():
    assert split_charges("211; 1203.2 - F; 11377 (A) - M") == ["211", "1203.2 - F", "11377 (A) - M"]
    assert split_charges(np.nan) == []


def test_classify_charge_level():
    assert classify_charge_level("422 (A) - F") == "Felony"
    assert classify_charge_level("11377 (A) - M") == "Misdemeanor"
    assert classify_charge_level("11364(A)") == "Unspecified"