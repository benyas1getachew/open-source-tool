from .contains import contains
from .exact import exact

REGISTRY = {
    "exact": exact,
    "contains": contains,
}


def get_evaluator(name):
    if name not in REGISTRY:
        raise ValueError(f"unknown evaluator: {name}")
    return REGISTRY[name]
