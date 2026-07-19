from prompteval.case import PromptCase
from prompteval.runner import run_case, run_suite
from prompteval.suite import Suite


def test_run_case_pass(mock):
    c = PromptCase(name="p", input="ping", expected="pong", evaluator="exact")
    r = run_case(c, mock)
    assert r.passed
    assert r.output == "pong"
    assert r.latency_ms >= 0


def test_run_suite_counts(mock):
    s = Suite(
        cases=[
            PromptCase(input="ping", expected="pong", evaluator="exact"),
            PromptCase(input="ping", expected="nope", evaluator="exact"),
        ]
    )
    results = run_suite(s, mock)
    assert len(results) == 2
    assert sum(r.passed for r in results) == 1


def test_provider_error_is_captured():
    # a provider that blows up should yield a failed result, not crash the whole run
    from prompteval.providers.base import Provider

    class Boom(Provider):
        name = "boom"

        def generate(self, prompt, **kw):
            raise RuntimeError("no")

    r = run_case(PromptCase(input="x", expected="x"), Boom())
    assert not r.passed
    assert "no" in (r.error or "")
