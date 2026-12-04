import pytest

from judge_merge import merge


def test_merge_averages_passes():
    p1 = [{"response_id": "r1", "measure": "m", "points": [0, 0, 0, 50, 50]}]
    p2 = [{"response_id": "r1", "measure": "m", "points": [0, 0, 50, 50, 0]}]
    out = merge([p1, p2])
    s = out["scores"][0]
    assert s["pmf"] == pytest.approx([0, 0, 0.25, 0.5, 0.25])
    assert s["expected"] == pytest.approx(4.0)
    assert s["passes"] == 2


def test_majority_missing_stays_missing():
    p1 = [{"response_id": "r1", "measure": "m", "status": "missing", "points": None}]
    p2 = [{"response_id": "r1", "measure": "m", "status": "missing", "points": None}]
    p3 = [{"response_id": "r1", "measure": "m", "points": [20, 20, 20, 20, 20]}]
    assert merge([p1, p2, p3])["scores"][0]["status"] == "missing"


def test_bad_sums_are_reported():
    p = [{"response_id": "r1", "measure": "m", "points": [10, 10, 10, 10, 10]}]
    assert merge([p])["problems"]
