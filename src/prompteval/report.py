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


def to_csv(results):
    # half-baked, proper quoting via the csv module is a TODO. not wired into write_report yet
    rows = ["case,passed,score,latency_ms"]
    for r in results:
        rows.append(f"{r.case},{r.passed},{r.score},{r.latency_ms}")
    return "\n".join(rows)


def write_report(results, path):
    p = Path(path)
    if p.suffix == ".md":
        p.write_text(to_markdown(results))
    else:
        p.write_text(to_json(results))
