import os

from .base import Provider

DEFAULT_MODEL = "llama-3.1-8b-instant"


class GroqProvider(Provider):
    """groq cloud api. needs GROQ_API_KEY in the environment."""

    name = "groq"

    def __init__(self, model=DEFAULT_MODEL, api_key=None):
        self.model = model
        self.api_key = api_key or os.getenv("GROQ_API_KEY")
        self._client = None

    def _client_(self):
        if self._client is None:
            from groq import Groq
            self._client = Groq(api_key=self.api_key)
        return self._client

    def generate(self, prompt, **kwargs):
        chat = self._client_().chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
        )
        return chat.choices[0].message.content
