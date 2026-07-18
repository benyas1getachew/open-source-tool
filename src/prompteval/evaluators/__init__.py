from .contains import contains
from .exact import exact
from .llm_judge import llm_judge
from .regex import regex
from .similarity import similarity

REGISTRY = {
    "exact": exact,
    "contains": contains,
    "regex": regex,
    "similarity": similarity,
    "llm_judge": llm_judge,
}


def get_evaluator(name):
    if name not in REGISTRY:
        raise ValueError(f"unknown evaluator: {name}")
    return REGISTRY[name]
