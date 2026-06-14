from .base import Provider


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
