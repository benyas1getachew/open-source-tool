from prompteval.evaluators import get_evaluator
from prompteval.providers import MockProvider


def test_exact_match():
    ev = get_evaluator("exact")
    assert ev("  4 ", "4").passed
    assert not ev("5", "4").passed


def test_exact_ignore_case():
    ev = get_evaluator("exact")
    assert ev("HELLO", "hello", ignore_case=True).passed


def test_contains():
    r = get_evaluator("contains")("the answer is 42", "42")
    assert r.passed


def test_contains_ignore_case():
    ev = get_evaluator("contains")
    assert ev("The Answer Is 42", "answer", ignore_case=True).passed
    assert not ev("The Answer", "answer").passed


def test_regex():
    ev = get_evaluator("regex")
    assert ev("order id ABC-123", r"[A-Z]+-\d+").passed
    assert not ev("nope", r"\d{4}").passed


def test_similarity_identical():
    p = MockProvider()
    r = get_evaluator("similarity")("hello world", "hello world", provider=p)
    assert r.passed
    assert r.score == 1.0


def test_llm_judge_high_score_passes():
    p = MockProvider(responses={"*": "5"})
    assert get_evaluator("llm_judge")("paris", "paris", provider=p).passed


def test_llm_judge_low_score_fails():
    p = MockProvider(responses={"*": "2"})
    assert not get_evaluator("llm_judge")("wrong", "right", provider=p).passed
