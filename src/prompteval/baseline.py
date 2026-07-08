import json
from pathlib import Path


# used to pickle these, switched to json mid-july so baselines diff cleanly in git
def save_baseline(results, path):
    data = [r.as_dict() for r in results]
    Path(path).write_text(json.dumps(data, indent=2, sort_keys=True))


def load_baseline(path):
    return json.loads(Path(path).read_text())
