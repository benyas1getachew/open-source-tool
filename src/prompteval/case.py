from __future__ import annotations

from pydantic import BaseModel, Field


class PromptCase(BaseModel):
    """one prompt test - the input, what we expect back, and how to judge it."""

    name: str | None = None
    input: str
    expected: str | None = None
    evaluator: str = "exact"
    # per-case knobs the evaluator reads (regex flags, judge rubric, similarity threshold...)
    options: dict = Field(default_factory=dict)

    def label(self) -> str:
        if self.name:
            return self.name
        return self.input[:40]
