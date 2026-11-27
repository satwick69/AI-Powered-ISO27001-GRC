"""Small, dependency-free helpers for reading the ISMS markdown documents."""

from __future__ import annotations

import datetime as dt
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Iterator, List, Optional, Sequence
from urllib.parse import unquote

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
EXTERNAL_RE = re.compile(r"^(?:[a-z][a-z0-9+.-]*:|#)", re.IGNORECASE)
SEPARATOR_RE = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?\s*$")
DATE_RE = re.compile(r"\b(\d{4}-\d{2}-\d{2})\b")
ACTION_RE = re.compile(r"\bACT-\d+\b")


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def strip_markup(text: str) -> str:
    """Remove bold/italic/code markers so headers like '**Risk ID**' match 'Risk ID'."""
    return re.sub(r"[*`_]", "", text).strip()


def split_row(line: str) -> List[str]:
    """Split a markdown table row into stripped cells."""
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    return [cell.strip() for cell in stripped.split("|")]


@dataclass
class Table:
    """A markdown table: normalised header names and rows as dicts."""

    header: List[str]
    rows: List[Dict[str, str]]
    line: int  # 1-based line number of the header row
    raw_rows: List[str] = field(default_factory=list)

    def has(self, *columns: str) -> bool:
        return all(col in self.header for col in columns)


def iter_tables(text: str) -> Iterator[Table]:
    """Yield every markdown table in the text."""
    lines = text.splitlines()
    i = 0
    while i < len(lines) - 1:
        if lines[i].lstrip().startswith("|") and SEPARATOR_RE.match(lines[i + 1]):
            header = [strip_markup(c) for c in split_row(lines[i])]
            rows: List[Dict[str, str]] = []
            raw: List[str] = []
            j = i + 2
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                cells = split_row(lines[j])
                rows.append(dict(zip(header, cells)))
                raw.append(lines[j])
                j += 1
            yield Table(header=header, rows=rows, line=i + 1, raw_rows=raw)
            i = j
        else:
            i += 1


def find_tables(text: str, *columns: str) -> List[Table]:
    """All tables whose header contains every given column."""
    return [t for t in iter_tables(text) if t.has(*columns)]


def find_table(text: str, *columns: str) -> Optional[Table]:
    tables = find_tables(text, *columns)
    return tables[0] if tables else None


def section(text: str, heading: str) -> str:
    """Return the text of a '## heading' section (up to the next '## ')."""
    pattern = re.compile(r"^##\s+" + re.escape(heading) + r"\s*$", re.MULTILINE)
    match = pattern.search(text)
    if not match:
        return ""
    rest = text[match.end():]
    nxt = re.search(r"^##\s", rest, re.MULTILINE)
    return rest[: nxt.start()] if nxt else rest


def changelog_rows(text: str) -> List[str]:
    """Raw lines of the Changelog table (empty list if there is none)."""
    table = find_table(section(text, "Changelog"), "Version", "Date")
    return table.raw_rows if table else []


def changelog_table(text: str) -> Optional[Table]:
    return find_table(section(text, "Changelog"), "Version", "Date")


def parse_date(value: str) -> Optional[dt.date]:
    match = DATE_RE.search(value or "")
    if not match:
        return None
    try:
        return dt.date.fromisoformat(match.group(1))
    except ValueError:
        return None


def links(text: str) -> List[str]:
    return LINK_RE.findall(text)


def relative_links(text: str) -> List[str]:
    return [link for link in links(text) if not EXTERNAL_RE.match(link)]


def link_target(source: Path, link: str) -> Path:
    """Resolve a relative markdown link against the file that contains it."""
    target = unquote(link.split("#", 1)[0])
    return (source.parent / target).resolve()


def frequency_days(text: str) -> Optional[int]:
    """Convert a written review frequency into a maximum age in days.

    'Quarterly', 'Every 6 months', 'every 12 months', 'Annual', 'Monthly'...
    Returns None when the text does not describe a repeating interval.
    """
    t = (text or "").lower()
    match = re.search(r"every\s+(\d+)\s+months?", t) or re.search(r"(\d+)\s+months?", t)
    if match:
        return int(round(int(match.group(1)) * 30.5)) + 1
    if "quarter" in t:
        return 92
    if "half" in t and "year" in t:
        return 184
    if "annual" in t or "year" in t:
        return 366
    if "month" in t:
        return 31
    if "week" in t:
        return 8
    return None


def ids_in(values: Sequence[str], pattern: re.Pattern) -> List[str]:
    found: List[str] = []
    for value in values:
        found.extend(pattern.findall(value or ""))
    return found
