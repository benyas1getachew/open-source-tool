from .base import EvalResult


# TODO redo this on top of provider embeddings instead of pulling in torch
def similarity(output, expected, **opts):
    raise NotImplementedError("similarity is being reworked to use provider embeddings")
