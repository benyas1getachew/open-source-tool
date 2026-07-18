import re

from .base import EvalResult

DEFAULT_RUBRIC = (
    "Score how well the candidate answer matches the reference answer, "
    "on a scale of 1 to 5. Reply with just the number."
)

JUDGE_TEMPLATE = """{rubric}

reference: {reference}
candidate: {candidate}
score:"""


def llm_judge(output, expected, provider=None, **opts):
    """use a model to grade the output. the judge should reply with a 1-5 score."""
    if provider is None:
        raise ValueError("llm_judge needs a provider to grade with")
    rubric = opts.get("rubric", DEFAULT_RUBRIC)
    threshold = opts.get("threshold", 4)
    prompt = JUDGE_TEMPLATE.format(rubric=rubric, reference=expected or "", candidate=output)
    raw = provider.generate(prompt)
    m = re.search(r"[1-5]", str(raw))
    if not m:
        return EvalResult.of(False, detail=f"no score in judge reply: {raw!r}")
    score = int(m.group(0))
    return EvalResult.of(score >= threshold, score=score / 5.0, detail=f"judge gave {score}")
