import json
from pathlib import Path


# used to pickle these, switched to json mid-july so baselines diff cleanly in git
def save_baseline(results, path):
    data = [r.as_dict() for r in results]
    Path(path).write_text(json.dumps(data, indent=2, sort_keys=True))


def load_baseline(path):
    return json.loads(Path(path).read_text())


def compare(baseline, results):
    """classify current results against a baseline (list of dicts)."""
    base = {r["case"]: r for r in baseline}
    out = {"regressions": [], "improvements": [], "new": []}
    for r in results:
        old = base.get(r.case)
        if old is None:
            out["new"].append(r.case)
        elif old["passed"] and not r.passed:
            out["regressions"].append(r.case)
        elif not old["passed"] and r.passed:
            out["improvements"].append(r.case)
    return out
