from .base import EvalResult

_model = None


def _get_model():
    global _model
    if _model is None:
        from sentence_transformers import SentenceTransformer
        _model = SentenceTransformer("all-MiniLM-L6-v2")
    return _model


def similarity(output, expected, **opts):
    """semantic similarity via sentence-transformers embeddings."""
    from sentence_transformers import util

    threshold = opts.get("threshold", 0.8)
    m = _get_model()
    emb = m.encode([output, expected or ""])
    score = float(util.cos_sim(emb[0], emb[1]))
    return EvalResult.of(score >= threshold, score=score)
