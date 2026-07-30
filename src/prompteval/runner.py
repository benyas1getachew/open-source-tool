from __future__ import annotations

import logging
import time

from .evaluators import get_evaluator
from .result import Result

log = logging.getLogger(__name__)


def rough_tokens(text):
    # cheap proxy. real tokenizers differ per model, this is just for a ballpark cost number
    return max(1, len(text) // 4)


def run_case(case, provider):
    t0 = time.perf_counter()
    try:
        out = provider.generate(case.input)
        # print("raw:", repr(out))
    except Exception as e:
        log.warning("provider %s failed on %s: %s", provider.name, case.label(), e)
        return Result(case=case.label(), output="", passed=False, error=str(e))
    dt = (time.perf_counter() - t0) * 1000
    fn = get_evaluator(case.evaluator)
    verdict = fn(out, case.expected, provider=provider, **case.options)
    return Result(
        case=case.label(),
        output=out,
        passed=verdict.passed,
        score=verdict.score,
        latency_ms=round(dt, 2),
        tokens=rough_tokens(out),
        detail=verdict.detail,
    )


def run_suite(suite, provider):
    # TODO run cases in parallel - they're independent and this is slow over a network provider
    results = []
    for c in suite.cases:
        results.append(run_case(c, provider))
    return results
