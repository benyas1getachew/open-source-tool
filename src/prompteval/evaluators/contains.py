from .base import EvalResult


def contains(output, expected, **opts):
    # true if expected shows up anywhere in the output
    return EvalResult.of((expected or "") in output)
