# first cut at a cli. just `run` for now, will grow.
import argparse
import sys

from .providers import get_provider
from .runner import run_suite
from .suite import load_suite


def cmd_run(args):
    suite = load_suite(args.suite)
    prov = get_provider(args.provider)
    results = run_suite(suite, prov)
    passed = sum(1 for r in results if r.passed)
    for r in results:
        mark = "ok" if r.passed else "FAIL"
        print(f"[{mark}] {r.case}")
    print(f"{passed}/{len(results)} passed")
    # TODO other output formats, and a compare command
    return 0 if passed == len(results) else 1


def main(argv=None):
    p = argparse.ArgumentParser(prog="prompteval")
    sub = p.add_subparsers(dest="cmd")
    rp = sub.add_parser("run")
    rp.add_argument("suite")
    rp.add_argument("--provider", default="mock")
    rp.set_defaults(func=cmd_run)
    args = p.parse_args(argv)
    if not getattr(args, "func", None):
        p.print_help()
        return 1
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
