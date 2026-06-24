from .contains import contains
from .exact import exact
from .regex import regex

REGISTRY = {
    "exact": exact,
    "contains": contains,
    "regex": regex,
}


def get_evaluator(name):
    if name not in REGISTRY:
        raise ValueError(f"unknown evaluator: {name}")
    return REGISTRY[name]
