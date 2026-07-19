import textwrap

from prompteval.suite import load_suite


def test_load_basic(tmp_path):
    f = tmp_path / "s.yaml"
    f.write_text(
        textwrap.dedent(
            """
            name: demo
            cases:
              - input: hi
                expected: hi
                evaluator: exact
            """
        )
    )
    suite = load_suite(f)
    assert suite.name == "demo"
    assert len(suite.cases) == 1
    assert suite.cases[0].evaluator == "exact"


def test_bare_list_of_cases(tmp_path):
    f = tmp_path / "s.yaml"
    f.write_text("- input: hi\n  expected: hi\n")
    suite = load_suite(f)
    assert len(suite.cases) == 1


def test_empty_expected_is_ok(tmp_path):
    # regression - loader used to crash stripping a null expected
    f = tmp_path / "s.yaml"
    f.write_text("cases:\n  - input: hi\n    expected:\n")
    suite = load_suite(f)
    assert suite.cases[0].expected is None
