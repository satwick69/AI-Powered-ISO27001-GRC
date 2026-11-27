#!/usr/bin/env python3
"""Generate CONTRIBUTIONS.md: which files are template, adapted or new.

The first commit of this repository imports the llm-iso27001 template
unchanged. Comparing every current file with that commit shows exactly what
this project changed or added. The output is generated from git, so it
cannot overstate the work done.

Usage:
    python scripts/generate_contributions.py            # write CONTRIBUTIONS.md
    python scripts/generate_contributions.py --check    # exit 1 if it is out of date
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = "CONTRIBUTIONS.md"
UPSTREAM = "https://github.com/kriss-b/llm-iso27001"


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True,
                          encoding="utf-8", check=True).stdout


def classify():
    root = git("rev-list", "--max-parents=0", "HEAD").split()[-1]
    template_files = set(git("ls-tree", "-r", "--name-only", root).splitlines())
    current = sorted(set(git("ls-files").splitlines()) | {OUTPUT})
    numstat = {}
    for line in git("diff", "--numstat", root, "--", ".").splitlines():
        added, removed, path = line.split("\t", 2)
        numstat[path] = (added, removed)
    rows = []
    for path in current:
        if path == OUTPUT:
            rows.append((path, "New", "generated", ""))
        elif path not in template_files:
            added, _ = numstat.get(path, ("?", "0"))
            rows.append((path, "New", added, ""))
        elif path in numstat:
            added, removed = numstat[path]
            rows.append((path, "Adapted", added, removed))
        else:
            rows.append((path, "Template", "", ""))
    deleted = sorted(template_files - set(current))
    return root, rows, deleted


def render(root: str, rows, deleted) -> str:
    counts = Counter(kind for _, kind, _, _ in rows)
    by_dir = defaultdict(Counter)
    for path, kind, _, _ in rows:
        top = path.split("/")[0] if "/" in path else "(root)"
        by_dir[top][kind] += 1
    lines = [
        "# Contributions",
        "",
        "> **Generated file** — do not edit by hand. Run `python scripts/generate_contributions.py`.",
        "",
        f"This repository started from the open-source template [kriss-b/llm-iso27001]({UPSTREAM}) (MIT), "
        f"imported unchanged in the first commit (`{root[:7]}`). Every file is compared with that commit:",
        "",
        "- **Template** — unchanged original work of the llm-iso27001 contributors.",
        "- **Adapted** — a template file changed in this project for the fictional company Vardhaka Pay "
        "(by the AI agent, under Satvik Balla's direction). "
        "Its Changelog records what changed; `git diff` against the first commit shows every line.",
        "- **New** — created in this project, directed by Satvik Balla and produced with the AI coding agent "
        "Claude Code (see the Roles section of [NOTICE.md](NOTICE.md)).",
        "",
        "## Summary",
        "",
        "| Kind | Files |",
        "|------|-------|",
        f"| Template (unchanged) | {counts['Template']} |",
        f"| Adapted | {counts['Adapted']} |",
        f"| New | {counts['New']} |",
        f"| Template files deleted | {len(deleted)} |",
        "",
        "## By folder",
        "",
        "| Folder | Template | Adapted | New |",
        "|--------|----------|---------|-----|",
    ]
    for top in sorted(by_dir):
        c = by_dir[top]
        lines.append(f"| `{top}` | {c['Template']} | {c['Adapted']} | {c['New']} |")
    lines += ["", "## All files", "", "| File | Kind | Lines added | Lines removed |",
              "|------|------|-------------|---------------|"]
    for path, kind, added, removed in rows:
        lines.append(f"| `{path}` | {kind} | {added} | {removed} |")
    if deleted:
        lines += ["", "## Template files deleted", ""] + [f"- `{p}`" for p in deleted]
    lines += ["", "To see every change since the template:", "", "```bash",
              "git diff --stat $(git rev-list --max-parents=0 HEAD) HEAD", "```", ""]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="exit 1 if CONTRIBUTIONS.md is out of date")
    args = parser.parse_args()
    content = render(*classify())
    target = ROOT / OUTPUT
    if args.check:
        current = target.read_text(encoding="utf-8") if target.exists() else ""
        if current != content:
            print(f"{OUTPUT} is out of date; run python scripts/generate_contributions.py", file=sys.stderr)
            return 1
        print(f"{OUTPUT} is up to date")
        return 0
    with target.open("w", encoding="utf-8", newline="\n") as handle:  # newline= works on Python 3.9
        handle.write(content)
    print(f"wrote {OUTPUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
