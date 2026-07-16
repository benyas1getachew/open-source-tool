from .base import Provider

DEFAULT_MODEL = "llama3.1"


class OllamaProvider(Provider):
    """local models via ollama. needs `ollama serve` running and the model pulled."""

    name = "ollama"

    def __init__(self, model=DEFAULT_MODEL, host=None):
        self.model = model
        self.host = host
        self._client = None

    def _client_(self):
        # lazy so ollama stays an optional dependency
        if self._client is None:
            import ollama
            self._client = ollama.Client(host=self.host) if self.host else ollama.Client()
        return self._client

    def generate(self, prompt, **kwargs):
        resp = self._client_().generate(model=self.model, prompt=prompt, options=kwargs or None)
        return resp["response"]

    def embed(self, text):
        resp = self._client_().embeddings(model=self.model, prompt=text)
        return resp["embedding"]
