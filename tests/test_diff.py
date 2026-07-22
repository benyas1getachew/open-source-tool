from prompteval.baseline import compare, load_baseline, save_baseline
from prompteval.result import Result


def _r(case, passed):
    return Result(case=case, output="", passed=passed, score=1.0 if passed else 0.0)


def test_baseline_roundtrip(tmp_path):
    results = [_r("a", True), _r("b", False)]
    path = tmp_path / "base.json"
    save_baseline(results, path)
    loaded = load_baseline(path)
    assert isinstance(loaded, list)
    assert loaded[0]["case"] == "a"
    assert loaded[0]["passed"] is True


def test_compare_flags_regression_and_improvement():
    base = [{"case": "a", "passed": True}, {"case": "b", "passed": False}]
    current = [_r("a", False), _r("b", True)]
    changes = compare(base, current)
    assert changes["regressions"] == ["a"]
    assert changes["improvements"] == ["b"]


def test_compare_flags_new_case():
    base = [{"case": "a", "passed": True}]
    current = [_r("a", True), _r("c", True)]
    changes = compare(base, current)
    assert changes["new"] == ["c"]
    assert not changes["regressions"]
