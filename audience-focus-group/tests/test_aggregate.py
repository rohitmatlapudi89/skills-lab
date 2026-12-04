import pytest

from aggregate import aggregate


def _panel(a_scores, b_scores, segment="s1", run=1, start=0):
    scores, key = [], {}
    for i, (a, b) in enumerate(zip(a_scores, b_scores), start=start):
        for v, e in (("A", a), ("B", b)):
            rid = f"{segment}-{run}-{i}-{v}"
            scores.append({"response_id": rid, "measure": "m", "status": "ok",
                           "expected": e, "top2": 0.5, "pmf": [0.2] * 5})
            key[rid] = {"persona_id": f"p{i}", "segment": segment, "variant": v, "run": run}
    return scores, key


def test_clear_winner():
    s, k = _panel([4.5, 4.4, 4.6, 4.5] * 10, [2.0, 2.2, 1.9, 2.1] * 10)
    out = aggregate(s, k, "m", n_boot=300)
    assert out["verdict"]["leader"] == "A"
    assert out["verdict"]["call"] == "clear"
    assert out["weights_source"].startswith("equal")


def test_too_close_to_call():
    s, k = _panel([3.0, 4.0, 3.5, 3.2] * 5, [3.1, 3.9, 3.4, 3.3] * 5)
    out = aggregate(s, k, "m", n_boot=300)
    assert out["verdict"]["call"] == "too close to call"


def test_weights_change_overall():
    s1, k1 = _panel([5.0] * 10, [1.0] * 10, segment="loves_A")
    s2, k2 = _panel([1.0] * 10, [5.0] * 10, segment="loves_B")
    s, k = s1 + s2, {**k1, **k2}
    assert aggregate(s, k, "m", {"loves_A": 0.9, "loves_B": 0.1}, n_boot=100)["verdict"]["leader"] == "A"
    assert aggregate(s, k, "m", {"loves_A": 0.1, "loves_B": 0.9}, n_boot=100)["verdict"]["leader"] == "B"


def test_missing_weight_is_an_error():
    s, k = _panel([4.0] * 5, [3.0] * 5)
    with pytest.raises(ValueError):
        aggregate(s, k, "m", {"other": 1.0}, n_boot=10)


def test_missing_answers_are_counted_not_scored():
    s, k = _panel([4.0] * 5, [3.0] * 5)
    s[0].update(status="missing", expected=None)
    out = aggregate(s, k, "m", n_boot=10)
    cell = next(c for c in out["cells"] if c["variant"] == "A")
    assert cell["missing"] == 1 and cell["n"] == 4


def test_repeat_runs_stability():
    s1, k1 = _panel([4.0] * 10, [3.0] * 10, run=1)
    s2, k2 = _panel([4.1] * 10, [3.0] * 10, run=2)
    out = aggregate(s1 + s2, {**k1, **k2}, "m", n_boot=50)
    assert out["repeat_runs"]["stable"] is True
    assert out["repeat_runs"]["times_led"]["A"] == 2
