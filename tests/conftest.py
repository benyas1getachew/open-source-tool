import pytest

from prompteval.providers import MockProvider


@pytest.fixture
def mock():
    return MockProvider(responses={"ping": "pong", "*": "echoed"})
