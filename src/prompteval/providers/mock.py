import hashlib

from .base import Provider


def _bucket(token, dim):
    h = hashlib.md5(token.encode()).hexdigest()
    return int(h, 16) % dim


class MockProvider(Provider):
    """deterministic provider for tests and offline runs. no network calls."""

    name = "mock"

    def __init__(self, responses=None, default=None):
        self.responses = responses or {}
        self.default = default

    def generate(self, prompt, **kwargs):
        if prompt in self.responses:
            return self.responses[prompt]
        if "*" in self.responses:
            return self.responses["*"]
        # echo the prompt back by default so contains/regex checks have something to bite on
        return self.default if self.default is not None else prompt

    def embed(self, text, dim=64):
        # hashed bag-of-words. deterministic, good enough to exercise the cosine path
        vec = [0.0] * dim
        for tok in text.lower().split():
            vec[_bucket(tok, dim)] += 1.0
        return vec
