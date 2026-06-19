from .base import Provider
from .mock import MockProvider
from .ollama import OllamaProvider

__all__ = ["Provider", "MockProvider", "OllamaProvider", "get_provider"]


def get_provider(spec, **kw):
    # spec is "mock", "ollama", or "ollama:mistral"
    name, _, model = spec.partition(":")
    if name == "mock":
        return MockProvider(**kw)
    if name == "ollama":
        if model:
            return OllamaProvider(model=model, **kw)
        return OllamaProvider(**kw)
    raise ValueError(f"unknown provider: {name}")
