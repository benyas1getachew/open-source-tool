from __future__ import annotations

import abc


class Provider(abc.ABC):
    """talks to a model. subclasses implement generate()."""

    name = "provider"

    @abc.abstractmethod
    def generate(self, prompt: str, **kwargs) -> str:
        raise NotImplementedError
