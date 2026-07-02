import json
from pathlib import Path

import typer

from .providers import get_provider
from .runner import run_suite
from .suite import load_suite

app = typer.Typer(add_completion=False, help="pytest for prompts")


@app.command()
def run(suite: str, provider: str = "mock", report: str = None):
    """run a suite against a provider and print pass/fail."""
    s = load_suite(suite)
    prov = get_provider(provider)
    results = run_suite(s, prov)
    passed = sum(1 for r in results if r.passed)
    for r in results:
        mark = "ok" if r.passed else "FAIL"
        line = f"[{mark}] {r.case}"
        if not r.passed and r.error:
            line += f"  ({r.error})"
        typer.echo(line)
    typer.echo(f"{passed}/{len(results)} passed")
    if report:
        Path(report).write_text(json.dumps([r.as_dict() for r in results], indent=2))
    raise typer.Exit(0 if passed == len(results) else 1)


if __name__ == "__main__":
    app()
