"""Render check results as console text, JSON or a GitHub Markdown summary."""

from __future__ import annotations

import json
from collections import Counter
from typing import List, Tuple

from .checks import FAIL, PASS, WARN, CheckInfo, Result

ICONS = {PASS: "✅", WARN: "⚠️", FAIL: "❌"}

Outcome = List[Tuple[CheckInfo, List[Result]]]


def overall(results: List[Result]) -> str:
    statuses = {r.status for r in results}
    return FAIL if FAIL in statuses else WARN if WARN in statuses else PASS


def totals(outcome: Outcome) -> Counter:
    return Counter(overall(results) for _, results in outcome)


def as_text(outcome: Outcome, verbose: bool = False) -> str:
    lines = []
    for info, results in outcome:
        status = overall(results)
        lines.append(f"[{status}] {info.id:<28} {info.title}  ({info.reference})")
        for r in results:
            if verbose or r.status != PASS:
                where = f" [{r.path}]" if r.path else ""
                lines.append(f"       {r.status}: {r.message}{where}")
    count = totals(outcome)
    lines.append("")
    lines.append(f"Summary: {count[PASS]} passed, {count[WARN]} with warnings, {count[FAIL]} failed "
                 f"({len(outcome)} checks)")
    return "\n".join(lines)


def as_json(outcome: Outcome, today: str) -> str:
    data = {
        "date": today,
        "summary": dict(totals(outcome)),
        "checks": [
            {
                "id": info.id,
                "title": info.title,
                "reference": info.reference,
                "status": overall(results),
                "results": [r.__dict__ for r in results],
            }
            for info, results in outcome
        ],
    }
    return json.dumps(data, indent=2, ensure_ascii=False)


def as_markdown(outcome: Outcome, today: str) -> str:
    count = totals(outcome)
    lines = [
        "## ISMS validation report",
        "",
        f"Date checked: **{today}** — {count[PASS]} passed, {count[WARN]} with warnings, {count[FAIL]} failed.",
        "",
        "| Status | Check | Reference | Details |",
        "|--------|-------|-----------|---------|",
    ]
    for info, results in outcome:
        status = overall(results)
        shown = [r for r in results if r.status != PASS] or results[:1]
        details = "<br>".join(f"{ICONS[r.status]} {r.message}" + (f" (`{r.path}`)" if r.path else "") for r in shown[:8])
        if len(shown) > 8:
            details += f"<br>… and {len(shown) - 8} more"
        lines.append(f"| {ICONS[status]} | {info.title} | {info.reference} | {details.replace('|', '/')} |")
    return "\n".join(lines) + "\n"
