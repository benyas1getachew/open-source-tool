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

TEMPLATE = """\
# a prompteval suite. run it with: prompteval run suite.yaml --provider mock
name: my suite
cases:
  - name: capital
    input: "what is the capital of france?"
    expected: "Paris"
    evaluator: contains

  - name: math
    input: "what is 2 + 2? reply with just the number"
    expected: "4"
    evaluator: exact
"""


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
        from .report import write_report
        write_report(results, report)
    if save_baseline:
        from .baseline import save_baseline as _save
        _save(results, save_baseline)
    raise typer.Exit(0 if passed == len(results) else 1)


@app.command()
def diff(baseline: str, suite: str, provider: str = "mock"):
    """rerun a suite and compare it against a saved baseline."""
    from .baseline import compare, load_baseline

    base = load_baseline(baseline)
    s = load_suite(suite)
    results = run_suite(s, get_provider(provider))
    changes = compare(base, results)
    for c in changes["regressions"]:
        console.print(f"[red]regression[/red]  {c}")
    for c in changes["improvements"]:
        console.print(f"[green]improved[/green]    {c}")
    for c in changes["new"]:
        console.print(f"[yellow]new[/yellow]        {c}")
    if not any(changes.values()):
        console.print("no changes vs baseline")
    raise typer.Exit(1 if changes["regressions"] else 0)


@app.command()
def compare(suite: str, providers: str = "mock"):
    """run the same suite against several providers (comma separated) and show a matrix."""
    s = load_suite(suite)
    names = [p.strip() for p in providers.split(",") if p.strip()]
    by_prov = {name: run_suite(s, get_provider(name)) for name in names}

    scored = {c.label(): {} for c in s.cases}
    for name in names:
        for r in by_prov[name]:
            scored[r.case][name] = r

    t = Table(show_header=True, header_style="bold")
    t.add_column("case")
    for name in names:
        t.add_column(name, justify="center")
    for label in scored:
        row = [label]
        for name in names:
            r = scored[label].get(name)
            row.append("ok" if (r and r.passed) else "FAIL")
        t.add_row(*row)
    console.print(t)

    totals = {name: sum(1 for r in by_prov[name] if r.passed) for name in names}
    for name in names:
        console.print(f"{name}: {totals[name]}/{len(s.cases)}")
    winner = max(totals, key=totals.get)
    console.print(f"winner: {winner}")


@app.command()
def init(path: str = typer.Argument("suite.yaml")):
    """write a starter suite file you can edit."""
    p = Path(path)
    if p.exists():
        typer.echo(f"{path} already exists, not overwriting")
        raise typer.Exit(1)
    p.write_text(TEMPLATE)
    typer.echo(f"wrote {path}")


if __name__ == "__main__":
    app()
