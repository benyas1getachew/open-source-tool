from .base import Provider
from .groq import GroqProvider
from .mock import MockProvider
from .ollama import OllamaProvider

__all__ = ["Provider", "MockProvider", "OllamaProvider", "GroqProvider", "get_provider"]


def get_provider(spec, **kw):
    # spec is "mock", "ollama", "ollama:mistral", "groq", "groq:llama-3.1-70b-versatile"
    name, _, model = spec.partition(":")
    if name == "mock":
        return MockProvider(**kw)
    if name == "ollama":
        if model:
            return OllamaProvider(model=model, **kw)
        return OllamaProvider(**kw)
    if name == "groq":
        if model:
            return GroqProvider(model=model, **kw)
        return GroqProvider(**kw)
    raise ValueError(f"unknown provider: {name}")
