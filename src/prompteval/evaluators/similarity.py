import math

from .base import EvalResult


def _cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    if na == 0 or nb == 0:
        return 0.0
    return dot / (na * nb)


def similarity(output, expected, provider=None, **opts):
    """cosine similarity between output and expected using the provider's embeddings."""
    if provider is None:
        raise ValueError("similarity needs a provider that supports embeddings")
    threshold = opts.get("threshold", 0.8)
    a = provider.embed(output)
    b = provider.embed(expected or "")
    score = _cosine(a, b)
    return EvalResult.of(score >= threshold, score=round(score, 4))
