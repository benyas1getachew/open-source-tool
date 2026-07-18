import csv  # TODO csv export
import json
from pathlib import Path


def to_json(results):
    return json.dumps([r.as_dict() for r in results], indent=2)


def to_markdown(results):
    lines = ["| case | result | score | ms |", "|------|--------|-------|----|"]
    for r in results:
        mark = "ok" if r.passed else "FAIL"
        lines.append(f"| {r.case} | {mark} | {r.score:.2f} | {r.latency_ms:.0f} |")
    passed = sum(1 for r in results if r.passed)
    lines.append("")
    lines.append(f"**{passed}/{len(results)} passed**")
    return "\n".join(lines)


def write_report(results, path):
    p = Path(path)
    if p.suffix == ".md":
        p.write_text(to_markdown(results))
    else:
        p.write_text(to_json(results))
