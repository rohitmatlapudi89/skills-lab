import json

from validate import check


def _write(folder, **files):
    for name, data in files.items():
        (folder / f"{name}.json").write_text(json.dumps(data))


def _good(tmp_path):
    _write(tmp_path,
           plan={"exposures": 2, "frozen": {"scoring_method": "scorer-agent", "isolation_mode": "isolated"}},
           key={"r1": {"segment": "Busy parents", "variant": "A", "persona_id": "p1"},
                "r2": {"segment": "Busy parents", "variant": "B", "persona_id": "p1"}},
           reactions=[{"response_id": "r1"}, {"response_id": "r2"}],
           scorer_input=[{"response_id": "r1", "measure": "m", "text": "I'd try it"},
                         {"response_id": "r2", "measure": "m", "text": "not for me"}],
           scores={"scores": [{"response_id": "r1", "measure": "m", "status": "ok", "pmf": [0, 0, .2, .4, .4]},
                              {"response_id": "r2", "measure": "m", "status": "ok", "pmf": [.5, .5, 0, 0, 0]}]},
           run_log={"scoring_method": "scorer-agent", "isolation_mode": "isolated"})


def test_clean_run_passes(tmp_path):
    _good(tmp_path)
    res = check(tmp_path)
    assert res["ok"], res


def test_extra_fields_to_scorer_fail(tmp_path):
    _good(tmp_path)
    _write(tmp_path, scorer_input=[{"response_id": "r1", "measure": "m", "text": "x", "segment": "Busy parents"}])
    assert not check(tmp_path)["ok"]


def test_segment_name_in_text_warns(tmp_path):
    _good(tmp_path)
    _write(tmp_path, scorer_input=[{"response_id": "r1", "measure": "m", "text": "as one of the busy parents I like it"}])
    assert check(tmp_path)["warnings"]


def test_changed_protocol_fails(tmp_path):
    _good(tmp_path)
    _write(tmp_path, run_log={"scoring_method": "ssr", "isolation_mode": "isolated"})
    assert not check(tmp_path)["ok"]


def test_bad_pmf_fails(tmp_path):
    _good(tmp_path)
    _write(tmp_path, scores={"scores": [{"response_id": "r1", "measure": "m", "status": "ok", "pmf": [.5, .5, .5, 0, 0]}]})
    assert not check(tmp_path)["ok"]
