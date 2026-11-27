#!/usr/bin/env python3
"""Validate the Vardhaka Pay ISMS repository.

Runs automated checks that the ISMS documents are complete and consistent:
links, naming, Changelogs, licence and template provenance, the Statements
of Applicability, the risk register, actions, evidence freshness, AI impact
assessments and the India regulatory overlay.

Usage:
    python scripts/validate.py                 # run all checks, exit 1 on failure
    python scripts/validate.py --list          # list checks and their ISO references
    python scripts/validate.py --only links soa-27001 --verbose
    python scripts/validate.py --today 2026-11-27 --json report.json
    python scripts/validate.py --markdown "$GITHUB_STEP_SUMMARY"

Exit codes: 0 = no failures (warnings allowed), 1 = at least one failure,
2 = invalid arguments.
"""

from __future__ import annotations

import argparse
import datetime as dt
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from isms_validator import __version__  # noqa: E402
from isms_validator.checks import FAIL, REGISTRY, Context, run_checks  # noqa: E402
from isms_validator.report import as_json, as_markdown, as_text, totals  # noqa: E402


def parse_args(argv=None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Validate the ISMS repository.")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent,
                        help="repository root (default: the parent of scripts/)")
    parser.add_argument("--today", type=dt.date.fromisoformat, default=None,
                        help="date used for freshness checks, YYYY-MM-DD (default: today)")
    parser.add_argument("--only", nargs="+", metavar="CHECK", help="run only these check IDs")
    parser.add_argument("--list", action="store_true", help="list available checks and exit")
    parser.add_argument("--verbose", "-v", action="store_true", help="show passing details too")
    parser.add_argument("--json", type=Path, metavar="FILE", help="also write a JSON report")
    parser.add_argument("--markdown", type=Path, metavar="FILE", help="also append a Markdown report (e.g. $GITHUB_STEP_SUMMARY)")
    parser.add_argument("--version", action="version", version=f"isms-validator {__version__}")
    return parser.parse_args(argv)


def main(argv=None) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    args = parse_args(argv)

    if args.list:
        for info in REGISTRY:
            print(f"{info.id:<28} {info.title}  ({info.reference})")
        return 0

    known = {info.id for info in REGISTRY}
    if args.only and set(args.only) - known:
        print(f"Unknown check(s): {', '.join(sorted(set(args.only) - known))}", file=sys.stderr)
        return 2

    today = args.today or dt.date.today()
    ctx = Context(root=args.root.resolve(), today=today)
    outcome = run_checks(ctx, args.only)

    print(as_text(outcome, verbose=args.verbose))
    if args.json:
        args.json.write_text(as_json(outcome, today.isoformat()), encoding="utf-8")
    if args.markdown:
        with args.markdown.open("a", encoding="utf-8") as handle:
            handle.write(as_markdown(outcome, today.isoformat()))

    return 1 if totals(outcome)[FAIL] else 0


if __name__ == "__main__":
    sys.exit(main())
