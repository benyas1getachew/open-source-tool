from .base import EvalResult


def exact(output, expected, **opts):
    """exact string match after stripping surrounding whitespace."""
    a = output.strip()
    b = (expected or "").strip()
    ok = a.lower() == b.lower() if opts.get("ignore_case") else a == b
    return EvalResult.of(ok)
