from __future__ import annotations

import yaml
from pydantic import BaseModel, Field

from .case import PromptCase


class Suite(BaseModel):
    name: str = "suite"
    provider: str | None = None
    cases: list[PromptCase] = Field(default_factory=list)


def load_suite(path):
    """read a yaml suite file into a Suite. accepts a bare list of cases too."""
    with open(path) as f:
        raw = yaml.safe_load(f)
    if isinstance(raw, list):
        raw = {"cases": raw}
    suite = Suite(**raw)
    # normalize trailing whitespace that block scalars love to add
    for c in suite.cases:
        if c.expected is not None:
            c.expected = c.expected.strip()
    return suite
