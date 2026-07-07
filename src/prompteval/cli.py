import json
from pathlib import Path

import typer
from rich.console import Console
from rich.table import Table

from .providers import get_provider
from .runner import run_suite
from .suite import load_suite

app = typer.Typer(add_completion=False, help="pytest for prompts")
console = Console()


def _render(results):
    t = Table(show_header=True, header_style="bold")
    t.add_column("case")
    t.add_column("result")
    t.add_column("score", justify="right")
    t.add_column("ms", justify="right")
    for r in results:
        status = "[green]ok[/green]" if r.passed else "[red]FAIL[/red]"
        t.add_row(r.case, status, f"{r.score:.2f}", f"{r.latency_ms:.0f}")
    console.print(t)


@app.command()
def run(suite: str, provider: str = "mock", report: str = None, save_baseline: str = None):
    """run a suite against a provider and print a results table."""
    s = load_suite(suite)
    prov = get_provider(provider)
    results = run_suite(s, prov)
    _render(results)
    passed = sum(1 for r in results if r.passed)
    console.print(f"{passed}/{len(results)} passed")
    if report:
        Path(report).write_text(json.dumps([r.as_dict() for r in results], indent=2))
    if save_baseline:
        from .baseline import save_baseline as _save
        _save(results, save_baseline)
    raise typer.Exit(0 if passed == len(results) else 1)


if __name__ == "__main__":
    app()
