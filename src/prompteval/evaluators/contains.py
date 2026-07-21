from .base import EvalResult


def contains(output, expected, **opts):
    # true if expected shows up anywhere in the output
    exp = expected or ""
    if opts.get("ignore_case"):
        return EvalResult.of(exp.lower() in output.lower())
    return EvalResult.of(exp in output)
