import pytest

from calibrate import apply_correction, calibrate, ks_similarity


def _bench(n, hit=True):
    out = []
    for i in range(n):
        out.append({"test_id": f"t{i}", "measure": "m", "scoring": "scorer-agent x3",
                    "real_winner": "A" if hit else "B",
                    "variants": {"A": {"synthetic_mean": 3.5 + i * 0.01, "real_mean": 3.2 + i * 0.01,
                                       "synthetic_pmf": [.1, .1, .2, .3, .3], "real_pmf": [.1, .1, .2, .3, .3]},
                                 "B": {"synthetic_mean": 3.0, "real_mean": 2.9,
                                       "synthetic_pmf": [.2, .2, .2, .2, .2], "real_pmf": [.2, .2, .2, .2, .2]}}})
    return out


def test_ks_similarity_identical_and_opposite():
    assert ks_similarity([.2] * 5, [.2] * 5) == pytest.approx(1)
    assert ks_similarity([1, 0, 0, 0, 0], [0, 0, 0, 0, 1]) == pytest.approx(0)


def test_status_levels():
    assert calibrate([])["status"] == "uncalibrated"
    assert calibrate(_bench(3))["status"] == "partial"
    assert calibrate(_bench(6))["status"] == "calibrated"
    assert calibrate(_bench(6, hit=False))["status"] == "uncalibrated"


def test_chance_rate_reported():
    assert calibrate(_bench(4))["chance_hit_rate"] == pytest.approx(0.5)


def test_correction_needs_ten_pairs_then_applies():
    assert calibrate(_bench(4))["linear_correction"] is None
    cal = calibrate(_bench(6))  # 12 pairs
    assert cal["linear_correction"]["pairs"] == 12
    res = apply_correction(cal, {"overall": [{"variant": "A", "weighted_mean": 3.5}]})
    assert "corrected_mean" in res["overall"][0]


def test_unknown_winner_is_an_error():
    b = _bench(1)
    b[0]["real_winner"] = "Z"
    with pytest.raises(ValueError):
        calibrate(b)
