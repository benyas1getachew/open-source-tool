from dataclasses import asdict, dataclass


@dataclass
class Result:
    case: str
    output: str
    passed: bool
    score: float = 0.0
    latency_ms: float = 0.0
    tokens: int = 0
    error: str | None = None
    detail: str = ""

    def as_dict(self):
        return asdict(self)
