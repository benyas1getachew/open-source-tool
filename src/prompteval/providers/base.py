from __future__ import annotations

import abc


class Provider(abc.ABC):
    """talks to a model. subclasses implement generate()."""

    name = "provider"

    @abc.abstractmethod
    def generate(self, prompt: str, **kwargs) -> str:
        raise NotImplementedError

    def embed(self, text: str):
        # only providers that support it override this
        raise NotImplementedError(f"{self.name} provider has no embeddings")
