from dataclasses import dataclass


@dataclass
class EvalResult:
    passed: bool
    score: float = 0.0
    detail: str = ""

    @classmethod
    def of(cls, passed, score=None, detail=""):
        s = score if score is not None else (1.0 if passed else 0.0)
        return cls(passed=bool(passed), score=s, detail=detail)
