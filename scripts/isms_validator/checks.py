"""Automated checks over the ISMS repository.

Each check is a function that receives a Context and returns a list of
Results. Checks are registered with the @check decorator together with the
ISO 27001 clause or control they support, so the report shows *why* each
check exists.

Requirements such as review frequencies are read from the ISMS documents
themselves (for example the backup procedure's table), never hard-coded,
so that changing a policy automatically changes what is checked.
"""

from __future__ import annotations

import datetime as dt
import re
import subprocess
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Dict, Iterable, List, Optional, Set, Tuple

from . import markdown as md

PASS, WARN, FAIL = "PASS", "WARN", "FAIL"

SOA_27001 = "statement_of_applicability.md"
SOA_42001 = "iso42001/statement_of_applicability_iso42001.md"
SOA_RECYF = "nis2/recyf/statement_of_applicability_recyf.md"
SOA_INDIA = "india/statement_of_applicability_india.md"
RISK_REGISTER = "risks/risks_register.md"
ACTIONS_REGISTER = "run/registers/actions_register.md"

ANNEX_A_COUNTS = {5: 37, 6: 8, 7: 14, 8: 34}  # ISO 27001:2022 Annex A: 93 controls
JUSTIFICATIONS = {"Risk", "Legal", "Contractual", "Business", "Baseline", "Excluded", "❓ TBC"}
STATUS_PREFIXES = ("✅", "⚠️", "❌", "❓")
ACTION_STATUSES = {"Open", "In progress", "Closed"}
RISK_MATRIX = {
    ("Low", "Low"): "Low", ("Low", "Medium"): "Low", ("Low", "High"): "Medium",
    ("Medium", "Low"): "Low", ("Medium", "Medium"): "Medium", ("Medium", "High"): "High",
    ("High", "Low"): "Medium", ("High", "Medium"): "High", ("High", "High"): "High",
}
SAMPLE_LABELS = ("Illustrative sample data", "Fictional organisation")

# Directories whose files must follow the AGENTS.md naming convention.
NAMING_RULES: Dict[str, Tuple[str, ...]] = {
    "policies": ("_policy.md",),
    "procedures": ("_procedure.md", "_plan.md", "_template.md"),
    "incidents": ("_plan.md", "_template.md", "_log.md"),
    "risks": ("_procedure.md", "_register.md"),
    "checks": ("_check.md",),
    "run/logs": ("_log.md",),
    "run/registers": ("_register.md",),
    "iso42001/policies": ("_policy.md",),
    "iso42001/procedures": ("_template.md", "_procedure.md", "_plan.md"),
    "iso42001/checks": ("_check.md",),
    "en18286/policies": ("_policy.md",),
    "nis2/recyf/checks": ("_check.md",),
    "india/checks": ("_check.md",),
}

# Documents that must carry a Changelog (AGENTS.md / README design principles).
CHANGELOG_DIRS = (
    "policies", "procedures", "incidents", "risks", "run/logs", "run/registers",
    "iso42001/policies", "iso42001/procedures", "en18286/policies",
)
REVIEWED_DIRS = ("policies", "procedures", "incidents", "risks", "iso42001/policies", "iso42001/procedures")


@dataclass
class Result:
    check: str
    status: str
    message: str
    path: Optional[str] = None


@dataclass
class Context:
    root: Path
    today: dt.date
    _cache: Dict[str, str] = field(default_factory=dict, repr=False)

    def path(self, rel: str) -> Path:
        return self.root / rel

    def exists(self, rel: str) -> bool:
        return self.path(rel).is_file()

    def text(self, rel: str) -> str:
        if rel not in self._cache:
            self._cache[rel] = self.path(rel).read_text(encoding="utf-8")
        return self._cache[rel]

    def rel(self, path: Path) -> str:
        return path.resolve().relative_to(self.root.resolve()).as_posix()

    def markdown_files(self) -> List[Path]:
        return sorted(p for p in self.root.rglob("*.md") if ".git" not in p.parts)

    def files_in(self, directory: str, pattern: str = "*.md") -> List[Path]:
        base = self.path(directory)
        return sorted(base.glob(pattern)) if base.is_dir() else []

    def git(self, *args: str) -> Optional[str]:
        try:
            out = subprocess.run(
                ["git", *args], cwd=self.root, capture_output=True, text=True,
                encoding="utf-8", check=True,
            )
        except (OSError, subprocess.CalledProcessError):
            return None
        return out.stdout


@dataclass
class CheckInfo:
    id: str
    title: str
    reference: str
    func: Callable[[Context], List[Result]]


REGISTRY: List[CheckInfo] = []


def check(check_id: str, title: str, reference: str):
    def decorator(func: Callable[[Context], List[Result]]):
        REGISTRY.append(CheckInfo(check_id, title, reference, func))
        return func
    return decorator


# --------------------------------------------------------------------------
# Helpers that read registers
# --------------------------------------------------------------------------

def soa_rows(ctx: Context, rel: str, id_pattern: str = r"A\.\d+(?:\.\d+)+") -> Dict[str, Dict[str, str]]:
    """Annex A rows of a Statement of Applicability, keyed by control ID."""
    rows: Dict[str, Dict[str, str]] = {}
    if not ctx.exists(rel):
        return rows
    for table in md.find_tables(ctx.text(rel), "Control"):
        for row in table.rows:
            cid = row.get("Control", "")
            if re.fullmatch(id_pattern, cid):
                rows[cid] = row
    return rows


def recyf_ids(ctx: Context) -> Set[str]:
    ids: Set[str] = set()
    if ctx.exists(SOA_RECYF):
        for table in md.iter_tables(ctx.text(SOA_RECYF)):
            for row in table.rows:
                first = row.get(table.header[0], "") if table.header else ""
                if re.fullmatch(r"[0-9]+\.[A-Z0-9.]+", first):
                    ids.add(first)
    return ids


def risk_rows(ctx: Context) -> List[Dict[str, str]]:
    table = md.find_table(ctx.text(RISK_REGISTER), "Risk ID", "Treatment option")
    return [r for r in (table.rows if table else []) if r.get("Risk ID")]


def action_rows(ctx: Context) -> List[Dict[str, str]]:
    table = md.find_table(ctx.text(ACTIONS_REGISTER), "Action ID", "Due date", "Status")
    return table.rows if table else []


def action_ids(ctx: Context) -> Set[str]:
    return {r["Action ID"] for r in action_rows(ctx)}


def cited_controls(ctx: Context) -> Dict[str, Set[str]]:
    """Controls cited by risks, split by framework prefix."""
    cited: Dict[str, Set[str]] = {"27001": set(), "42001": set(), "recyf": set()}
    for row in risk_rows(ctx):
        for raw in row.get("Treatment controls", "").split(","):
            ident = raw.strip()
            if not ident or ident == "—":
                continue
            if ident.startswith("42001:"):
                cited["42001"].add(ident[len("42001:"):])
            elif ident.startswith("recyf:"):
                cited["recyf"].add(ident[len("recyf:"):])
            else:
                cited["27001"].add(ident)
    return cited


def latest_date(rows: Iterable[Dict[str, str]], column: str) -> Optional[dt.date]:
    dates = [d for d in (md.parse_date(r.get(column, "")) for r in rows) if d]
    return max(dates) if dates else None


def age_result(check_id: str, what: str, last: Optional[dt.date], max_days: Optional[int],
               today: dt.date, path: str) -> Result:
    if max_days is None:
        return Result(check_id, WARN, f"{what}: no review frequency could be read", path)
    if last is None:
        return Result(check_id, FAIL, f"{what}: no dated entry found (required every {max_days} days)", path)
    age = (today - last).days
    if age > max_days:
        return Result(check_id, FAIL, f"{what}: last on {last} ({age} days ago) — older than the {max_days}-day limit", path)
    return Result(check_id, PASS, f"{what}: last on {last} ({age} days ago, limit {max_days})", path)


# --------------------------------------------------------------------------
# Documentation integrity
# --------------------------------------------------------------------------

@check("links", "Every relative link points to an existing file", "Clause 7.5.3")
def check_links(ctx: Context) -> List[Result]:
    results: List[Result] = []
    count = 0
    for path in ctx.markdown_files():
        for link in md.relative_links(md.read_text(path)):
            count += 1
            if not md.link_target(path, link).exists():
                results.append(Result("links", FAIL, f"broken link: {link}", ctx.rel(path)))
    if not results:
        results.append(Result("links", PASS, f"{count} relative links resolve"))
    return results


@check("naming", "File names follow the AGENTS.md naming convention", "Clause 7.5.2")
def check_naming(ctx: Context) -> List[Result]:
    results: List[Result] = []
    checked = 0
    for directory, suffixes in NAMING_RULES.items():
        for path in ctx.files_in(directory):
            checked += 1
            if not path.name.endswith(suffixes) and not path.name.startswith("statement_of_applicability"):
                results.append(Result("naming", FAIL, f"name should end with one of {', '.join(suffixes)}", ctx.rel(path)))
    if not results:
        results.append(Result("naming", PASS, f"{checked} files follow the naming convention"))
    return results


@check("changelog", "Policies, procedures, registers and logs end with a valid Changelog", "Clause 7.5.2")
def check_changelog(ctx: Context) -> List[Result]:
    results: List[Result] = []
    checked = 0
    for directory in CHANGELOG_DIRS:
        for path in ctx.files_in(directory):
            checked += 1
            table = md.changelog_table(md.read_text(path))
            rel = ctx.rel(path)
            if not table or not table.rows:
                results.append(Result("changelog", FAIL, "missing Changelog table", rel))
                continue
            for row in table.rows:
                date = row.get("Date", "")
                if date != "TBD" and not md.parse_date(date):
                    results.append(Result("changelog", FAIL, f"invalid Changelog date '{date}'", rel))
                if not row.get("Owner") or not row.get("Approver"):
                    results.append(Result("changelog", FAIL, "Changelog row without owner or approver", rel))
    if not results:
        results.append(Result("changelog", PASS, f"{checked} documents have a valid Changelog"))
    return results


@check("document-review", "Every policy and procedure was reviewed within 12 months", "A.5.36, A.5.1")
def check_document_review(ctx: Context) -> List[Result]:
    isms = ctx.text("policies/isms_policy.md") if ctx.exists("policies/isms_policy.md") else ""
    match = re.search(r"Review frequency:\s*([^.*]+)", isms)
    max_days = md.frequency_days(match.group(1)) if match else 367
    results: List[Result] = []
    checked = 0
    for directory in REVIEWED_DIRS:
        for path in ctx.files_in(directory):
            table = md.changelog_table(md.read_text(path))
            if not table:
                continue
            checked += 1
            last = latest_date(table.rows, "Date")
            rel = ctx.rel(path)
            if last is None:
                results.append(Result("document-review", FAIL, "never reviewed (all Changelog dates are TBD)", rel))
            elif (ctx.today - last).days > max_days:
                results.append(Result("document-review", FAIL, f"last reviewed {last}, older than {max_days} days", rel))
    if not results:
        results.append(Result("document-review", PASS, f"{checked} documents reviewed within {max_days} days"))
    return results


# --------------------------------------------------------------------------
# Licence, attribution and honesty
# --------------------------------------------------------------------------

def template_root(ctx: Context) -> Optional[str]:
    out = ctx.git("rev-list", "--max-parents=0", "HEAD")
    if not out:
        return None
    roots = out.split()
    return roots[-1] if roots else None


@check("licence", "Original MIT notice and credits are preserved", "A.5.32")
def check_licence(ctx: Context) -> List[Result]:
    results: List[Result] = []
    licence = ctx.text("LICENSE.md") if ctx.exists("LICENSE.md") else ""
    for required in ("Copyright (c) 2026 llm-iso27001 contributors",
                     "Permission is hereby granted, free of charge",
                     "The above copyright notice and this permission notice shall be included"):
        if required not in licence:
            results.append(Result("licence", FAIL, f"LICENSE.md is missing: '{required}'", "LICENSE.md"))
    if not ctx.exists("NOTICE.md") or "kriss-b/llm-iso27001" not in ctx.text("NOTICE.md"):
        results.append(Result("licence", FAIL, "NOTICE.md must credit kriss-b/llm-iso27001", "NOTICE.md"))
    credits = ctx.text("CREDITS.md") if ctx.exists("CREDITS.md") else ""
    root = template_root(ctx)
    original = ctx.git("show", f"{root}:CREDITS.md") if root else None
    if original:
        for line in original.splitlines():
            if line.startswith("| [") and line not in credits.splitlines():
                results.append(Result("licence", FAIL, f"original CREDITS.md row removed: {line[:60]}…", "CREDITS.md"))
    else:
        results.append(Result("licence", WARN, "git history unavailable; CREDITS.md rows not compared with the template", "CREDITS.md"))
    if not results:
        results.append(Result("licence", PASS, "MIT notice, NOTICE.md and all original CREDITS rows present"))
    return results


@check("template-provenance", "Template content is preserved and every change is recorded", "Clause 7.5.3")
def check_template_provenance(ctx: Context) -> List[Result]:
    root = template_root(ctx)
    files = ctx.git("ls-tree", "-r", "--name-only", root) if root else None
    if not files:
        return [Result("template-provenance", WARN, "git history unavailable (use a full clone); provenance not checked")]
    results: List[Result] = []
    adapted = unchanged = 0
    for rel in files.splitlines():
        if not ctx.exists(rel):
            results.append(Result("template-provenance", FAIL, "template file was deleted", rel))
            continue
        if not rel.endswith(".md"):
            continue
        original = ctx.git("show", f"{root}:{rel}") or ""
        current = ctx.text(rel)
        original_rows = md.changelog_rows(original)
        current_rows = md.changelog_rows(current)
        current_set = set(current_rows)
        for row in original_rows:
            if row not in current_set:
                results.append(Result("template-provenance", FAIL, f"template Changelog row changed or removed: {row[:50]}…", rel))
        if original.replace("\r\n", "\n") == current.replace("\r\n", "\n"):
            unchanged += 1
        else:
            adapted += 1
            if original_rows and len(current_rows) <= len(original_rows):
                results.append(Result("template-provenance", FAIL, "template document changed without a new Changelog row", rel))
    if not results:
        results.append(Result("template-provenance", PASS,
                              f"{adapted} template files adapted with Changelog entries, {unchanged} unchanged, none deleted"))
    return results


CLAIM_RE = re.compile(
    r"\b(?:Vardhaka Pay|the Company|we)\b[^.|]*?\b(?:is|are|has been|have been|became)\s+"
    r"(?:now\s+)?(?:ISO(?:/IEC)?\s*\d+(?::\d+)?\s+)?certified",
    re.IGNORECASE,
)
NEGATIONS = ("not ", "never", "n't", "no certification")


@check("no-certification-claims", "No document claims that Vardhaka Pay is certified", "Honesty rule")
def check_certification_claims(ctx: Context) -> List[Result]:
    results: List[Result] = []
    for path in ctx.markdown_files():
        rel = ctx.rel(path)
        if rel.startswith("docs/history/"):
            continue
        for number, line in enumerate(md.read_text(path).splitlines(), 1):
            for match in CLAIM_RE.finditer(line):
                # Look at the whole sentence up to the match, so that
                # "it does not mean that Vardhaka Pay is certified" is allowed.
                sentence_start = max(line.rfind(". ", 0, match.start()), line.rfind("|", 0, match.start())) + 1
                sentence = line[sentence_start:match.end()].lower()
                if not any(neg in sentence for neg in NEGATIONS):
                    results.append(Result("no-certification-claims", FAIL, f"line {number}: '{match.group(0)}'", rel))
    for rel in ("README.md", "NOTICE.md"):
        if ctx.exists(rel) and "not ISO 27001 certified" not in ctx.text(rel).replace("**", ""):
            results.append(Result("no-certification-claims", FAIL, "must state that the ISMS is not ISO 27001 certified", rel))
    if not results:
        results.append(Result("no-certification-claims", PASS, "no certification claims; README and NOTICE state 'not certified'"))
    return results


@check("sample-data-labels", "Fictional evidence is labelled as illustrative", "Honesty rule")
def check_sample_labels(ctx: Context) -> List[Result]:
    targets = [p for d in ("run/logs", "run/registers") for p in ctx.files_in(d)]
    targets += [p for p in ctx.files_in("run/records")]
    targets += [ctx.path(RISK_REGISTER), ctx.path("incidents/incidents_log.md")]
    results: List[Result] = []
    for path in targets:
        if path.is_file() and not any(label in md.read_text(path) for label in SAMPLE_LABELS):
            results.append(Result("sample-data-labels", FAIL, "missing 'Illustrative sample data' label", ctx.rel(path)))
    if not results:
        results.append(Result("sample-data-labels", PASS, f"{len(targets)} evidence files are labelled"))
    return results


@check("placeholder-removed", "The template placeholder company is replaced", "Clause 4.1")
def check_placeholder(ctx: Context) -> List[Result]:
    results: List[Result] = []
    for path in ctx.markdown_files():
        rel = ctx.rel(path)
        if rel.startswith(("docs/", "run/records/examples/")):
            continue
        for number, line in enumerate(md.read_text(path).splitlines(), 1):
            if "acme" in line.lower() and "placeholder" not in line.lower():
                results.append(Result("placeholder-removed", FAIL, f"line {number} still names the placeholder company", rel))
    return results or [Result("placeholder-removed", PASS, "no placeholder company names remain")]


# --------------------------------------------------------------------------
# Statements of Applicability and risk management
# --------------------------------------------------------------------------

def _check_soa(ctx: Context, check_id: str, rel: str, expected: Optional[Set[str]]) -> List[Result]:
    rows = soa_rows(ctx, rel)
    acts = action_ids(ctx)
    results: List[Result] = []
    if expected is not None:
        missing, extra = expected - set(rows), set(rows) - expected
        if missing:
            results.append(Result(check_id, FAIL, f"missing controls: {', '.join(sorted(missing))}", rel))
        if extra:
            results.append(Result(check_id, FAIL, f"unexpected controls: {', '.join(sorted(extra))}", rel))
    for cid, row in rows.items():
        just = row.get("Inclusion / exclusion justification", "")
        status = row.get("Implementation status", "")
        tokens = [t.split(" —")[0].strip() for t in just.split(",") if t.strip()]
        if not tokens or any(t not in JUSTIFICATIONS for t in tokens):
            results.append(Result(check_id, FAIL, f"{cid}: invalid justification '{just}'", rel))
        if not status.startswith(STATUS_PREFIXES):
            results.append(Result(check_id, FAIL, f"{cid}: invalid status '{status}'", rel))
        if status.startswith("❓") or "TBC" in just:
            results.append(Result(check_id, WARN, f"{cid}: not yet assessed", rel))
        if status.startswith("⚠️"):
            refs = set(md.ACTION_RE.findall(status))
            if not refs:
                results.append(Result(check_id, FAIL, f"{cid}: partial status without a closing action", rel))
            for ref in refs - acts:
                results.append(Result(check_id, FAIL, f"{cid}: action {ref} not in the actions register", rel))
        if "Excluded" not in just and not md.links(row.get("Document", "")):
            results.append(Result(check_id, FAIL, f"{cid}: no implementing document linked", rel))
    if not results:
        results.append(Result(check_id, PASS, f"{len(rows)} controls assessed with justification, status and documents", rel))
    return results


@check("soa-27001", "ISO 27001 SoA lists all 93 Annex A controls, each fully assessed", "Clause 6.1.3 d)")
def check_soa_27001(ctx: Context) -> List[Result]:
    expected = {f"A.{theme}.{n}" for theme, count in ANNEX_A_COUNTS.items() for n in range(1, count + 1)}
    return _check_soa(ctx, "soa-27001", SOA_27001, expected)


@check("soa-42001", "ISO 42001 SoA controls are fully assessed", "ISO 42001 Clause 6.1.3")
def check_soa_42001(ctx: Context) -> List[Result]:
    return _check_soa(ctx, "soa-42001", SOA_42001, None)


@check("risk-treatment", "Risk treatment controls match the SoAs (template check clause_08_03)", "Clause 6.1.3, 8.3")
def check_risk_treatment(ctx: Context) -> List[Result]:
    results: List[Result] = []
    soa = {"27001": soa_rows(ctx, SOA_27001), "42001": soa_rows(ctx, SOA_42001)}
    recyf = recyf_ids(ctx)
    for row in risk_rows(ctx):
        rid = row["Risk ID"]
        option = row.get("Treatment option", "")
        ids = [i.strip() for i in row.get("Treatment controls", "").split(",") if i.strip() and i.strip() != "—"]
        if option == "Mitigate" and not ids:
            results.append(Result("risk-treatment", FAIL, f"{rid}: Mitigate risk without treatment controls", RISK_REGISTER))
        for ident in ids:
            if ident.startswith("42001:"):
                ok = ident[6:] in soa["42001"]
            elif ident.startswith("recyf:"):
                ok = ident[6:] in recyf
            else:
                ok = ident in soa["27001"]
            if not ok:
                results.append(Result("risk-treatment", FAIL, f"{rid}: control {ident} not found in its SoA", RISK_REGISTER))
    cited = cited_controls(ctx)
    for framework, rel in (("27001", SOA_27001), ("42001", SOA_42001)):
        for cid, row in soa[framework].items():
            just = row.get("Inclusion / exclusion justification", "")
            if "Risk" in just and cid not in cited[framework]:
                results.append(Result("risk-treatment", FAIL, f"{cid}: justified by Risk but cited by no risk", rel))
            if cid in cited[framework] and "Risk" not in just:
                results.append(Result("risk-treatment", WARN, f"{cid}: cited by a risk but not justified by Risk", rel))
    if not results:
        total = sum(len(v) for v in cited.values())
        results.append(Result("risk-treatment", PASS, f"{len(risk_rows(ctx))} risks; {total} cited controls all resolve; Risk justifications consistent"))
    return results


@check("risk-register", "Risk levels follow the matrix and treatments are tracked", "Clause 6.1.2, 8.2")
def check_risk_register(ctx: Context) -> List[Result]:
    results: List[Result] = []
    rows = risk_rows(ctx)
    acts = action_ids(ctx)
    seen: Set[str] = set()
    for row in rows:
        rid = row["Risk ID"]
        if rid in seen:
            results.append(Result("risk-register", FAIL, f"duplicate risk ID {rid}", RISK_REGISTER))
        seen.add(rid)
        key = (row.get("Likelihood", ""), row.get("Impact", ""))
        expected = RISK_MATRIX.get(key)
        if expected is None:
            results.append(Result("risk-register", FAIL, f"{rid}: invalid likelihood/impact {key}", RISK_REGISTER))
        elif expected != row.get("Risk Level"):
            results.append(Result("risk-register", FAIL, f"{rid}: level should be {expected} for {key}", RISK_REGISTER))
        for field in ("Owner", "Residual Risk", "Treatment option"):
            if not row.get(field):
                results.append(Result("risk-register", FAIL, f"{rid}: empty {field}", RISK_REGISTER))
        refs = set(md.ACTION_RE.findall(row.get("Treatment rationale", "")))
        for ref in refs - acts:
            results.append(Result("risk-register", FAIL, f"{rid}: action {ref} not in the actions register", RISK_REGISTER))
        if row.get("Treatment option") in ("Mitigate", "Transfer") and row.get("Status") != "Done" and not refs:
            results.append(Result("risk-register", FAIL, f"{rid}: open treatment without a tracked action", RISK_REGISTER))
    if not results:
        results.append(Result("risk-register", PASS, f"{len(rows)} risks consistent with the matrix; treatments tracked"))
    return results


@check("actions", "No overdue or invalid actions (template check clause_10_02)", "Clause 10.2")
def check_actions(ctx: Context) -> List[Result]:
    results: List[Result] = []
    rows = action_rows(ctx)
    seen: Set[str] = set()
    for row in rows:
        aid = row.get("Action ID", "")
        if aid in seen:
            results.append(Result("actions", FAIL, f"duplicate action ID {aid}", ACTIONS_REGISTER))
        seen.add(aid)
        status = row.get("Status", "")
        due = md.parse_date(row.get("Due date", ""))
        if status not in ACTION_STATUSES:
            results.append(Result("actions", FAIL, f"{aid}: invalid status '{status}'", ACTIONS_REGISTER))
        if due is None:
            results.append(Result("actions", FAIL, f"{aid}: invalid due date", ACTIONS_REGISTER))
        elif due < ctx.today and status != "Closed":
            results.append(Result("actions", FAIL, f"{aid}: overdue since {due} ({status})", ACTIONS_REGISTER))
    if not results:
        open_count = sum(1 for r in rows if r.get("Status") != "Closed")
        results.append(Result("actions", PASS, f"{len(rows)} actions, {open_count} open, none overdue"))
    return results


# --------------------------------------------------------------------------
# Evidence: is the ISMS actually operating?
# --------------------------------------------------------------------------

@check("evidence-access-reviews", "Access reviews happen as often as the policy requires", "A.5.18, A.8.2")
def check_access_reviews(ctx: Context) -> List[Result]:
    policy = ctx.text("policies/access_control_policy.md")
    match = re.search(r"Access rights shall be \**reviewed (\w+)", policy)
    max_days = md.frequency_days(match.group(1)) if match else None
    table = md.find_table(ctx.text("run/logs/access_review_log.md"), "Date", "Scope")
    last = latest_date(table.rows if table else [], "Date")
    return [age_result("evidence-access-reviews", "Access review", last, max_days, ctx.today, "run/logs/access_review_log.md")]


@check("evidence-backups", "Each backup type is restore-tested at its required frequency", "A.8.13")
def check_backups(ctx: Context) -> List[Result]:
    proc = md.find_table(ctx.text("procedures/backup_procedure.md"), "Backup type", "Restore test frequency")
    log = md.find_table(ctx.text("run/logs/backup_restore_test_log.md"), "Date", "Backup tested")
    if not proc:
        return [Result("evidence-backups", FAIL, "backup procedure has no 'Backup type' table", "procedures/backup_procedure.md")]
    results = []
    for row in proc.rows:
        btype = md.strip_markup(row["Backup type"])
        tests = [r for r in (log.rows if log else []) if r.get("Backup tested") == btype]
        results.append(age_result("evidence-backups", f"Restore test of '{btype}'", latest_date(tests, "Date"),
                                  md.frequency_days(row["Restore test frequency"]), ctx.today, "run/logs/backup_restore_test_log.md"))
    return results


@check("evidence-training", "Each training session type is delivered at its required frequency", "A.6.3, Clause 7.2")
def check_training(ctx: Context) -> List[Result]:
    proc = md.find_table(ctx.text("procedures/employee_training_procedure.md"), "Session type", "Required frequency")
    log = md.find_table(ctx.text("run/logs/training_log.md"), "Date", "Session type")
    if not proc:
        return [Result("evidence-training", FAIL, "training procedure has no session type table", "procedures/employee_training_procedure.md")]
    results = []
    for row in proc.rows:
        stype = row["Session type"]
        days = md.frequency_days(row["Required frequency"])
        sessions = [r for r in (log.rows if log else []) if r.get("Session type") == stype]
        if days is None:
            status = PASS if sessions else WARN
            results.append(Result("evidence-training", status, f"'{stype}': per-person deadline ({row['Required frequency']}); {len(sessions)} session(s) logged", "run/logs/training_log.md"))
            continue
        results.append(age_result("evidence-training", f"'{stype}'", latest_date(sessions, "Date"), days, ctx.today, "run/logs/training_log.md"))
    return results


@check("evidence-audits", "Each audit type in the audit policy is performed at its frequency", "Clause 9.2, A.5.35")
def check_audits(ctx: Context) -> List[Result]:
    policy = md.find_table(ctx.text("policies/audit_policy.md"), "Audit Type", "Frequency")
    log = md.find_table(ctx.text("run/logs/audit_log.md"), "Date", "Audit type")
    results = []
    for row in (policy.rows if policy else []):
        atype = row["Audit Type"]
        entries = [r for r in (log.rows if log else []) if r.get("Audit type") == atype]
        results.append(age_result("evidence-audits", atype, latest_date(entries, "Date"),
                                  md.frequency_days(row["Frequency"]), ctx.today, "run/logs/audit_log.md"))
    return results or [Result("evidence-audits", FAIL, "audit policy has no audit type table", "policies/audit_policy.md")]


@check("evidence-management-review", "A management review was completed within the required interval", "Clause 9.3")
def check_management_review(ctx: Context) -> List[Result]:
    match = re.search(r"Management review interval:\s*([^.*]+)", ctx.text("policies/isms_policy.md"))
    max_days = md.frequency_days(match.group(1)) if match else None
    dates = []
    for path in ctx.files_in("run/records", "management_review_*.md"):
        found = re.search(r"\*\*Date:\*\*\s*(\d{4}-\d{2}-\d{2})", md.read_text(path))
        if found:
            dates.append(dt.date.fromisoformat(found.group(1)))
    return [age_result("evidence-management-review", "Management review", max(dates) if dates else None,
                       max_days, ctx.today, "run/records")]


@check("evidence-registers", "Assets, suppliers, AI systems, risks and threat intelligence are kept current", "A.5.9, A.5.22, A.5.7, Clause 8.2")
def check_registers(ctx: Context) -> List[Result]:
    year = 366
    results = []
    assets = md.find_table(ctx.text("run/registers/assets_register.md"), "Asset ID", "Last reviewed")
    stale = [r["Asset ID"] for r in (assets.rows if assets else [])
             if (d := md.parse_date(r.get("Last reviewed", ""))) is None or (ctx.today - d).days > year]
    results.append(Result("evidence-registers", FAIL if stale else PASS,
                          f"assets not reviewed within {year} days: {', '.join(stale)}" if stale else f"{len(assets.rows) if assets else 0} assets reviewed within {year} days",
                          "run/registers/assets_register.md"))
    suppliers = md.find_table(ctx.text("run/registers/suppliers_register.md"), "Supplier ID", "Next review")
    overdue = [r["Supplier ID"] for r in (suppliers.rows if suppliers else [])
               if (d := md.parse_date(r.get("Next review", ""))) is None or d < ctx.today]
    results.append(Result("evidence-registers", FAIL if overdue else PASS,
                          f"supplier reviews overdue: {', '.join(overdue)}" if overdue else f"{len(suppliers.rows) if suppliers else 0} suppliers with a future review date",
                          "run/registers/suppliers_register.md"))
    intel = md.find_table(ctx.text("run/logs/threat_intel_log.md"), "Date", "Feed")
    results.append(age_result("evidence-registers", "Threat intelligence entry", latest_date(intel.rows if intel else [], "Date"),
                              year, ctx.today, "run/logs/threat_intel_log.md"))
    freq = re.search(r"Review frequency:\s*([^.*]+)", ctx.text("policies/risk_assessment_policy.md"))
    table = md.changelog_table(ctx.text(RISK_REGISTER))
    results.append(age_result("evidence-registers", "Risk register review", latest_date(table.rows if table else [], "Date"),
                              md.frequency_days(freq.group(1)) if freq else None, ctx.today, RISK_REGISTER))
    return results


@check("ai-impact-assessments", "Every active AI system has a complete impact assessment", "ISO 42001 A.5.2–A.5.5, A.8.3")
def check_ai_assessments(ctx: Context) -> List[Result]:
    rel = "run/registers/ai_systems_register.md"
    table = md.find_table(ctx.text(rel), "AI System ID", "Impact Assessment Link")
    results = []
    for row in (table.rows if table else []):
        if row.get("Status") != "Active":
            continue
        sid = row["AI System ID"]
        links = md.relative_links(row.get("Impact Assessment Link", ""))
        if not links:
            results.append(Result("ai-impact-assessments", FAIL, f"{sid}: no impact assessment linked", rel))
            continue
        target = md.link_target(ctx.path(rel), links[0])
        if not target.is_file():
            results.append(Result("ai-impact-assessments", FAIL, f"{sid}: linked assessment does not exist", rel))
            continue
        text = md.read_text(target)
        problems = []
        if "## Interested Parties" not in text:
            problems.append("no affected individuals or groups")
        if not re.search(r"^\| Societal harm\s*\|\s*[^|\s]", text, re.MULTILINE):
            problems.append("societal impact not assessed")
        users = md.find_table(md.section(text, "Information for Users"), "Field", "Details")
        contact = next((r["Details"] for r in (users.rows if users else []) if r.get("Field") == "Contact"), "")
        if "customer-facing" in row.get("Deployment Context", "") and (not contact or contact.startswith("[")):
            problems.append("no external reporting route")
        if "*signed*" not in text:
            problems.append("not approved")
        status = FAIL if problems else PASS
        results.append(Result("ai-impact-assessments", status,
                              f"{sid}: " + ("; ".join(problems) if problems else "complete, approved, reporting route recorded"),
                              ctx.rel(target)))
    return results or [Result("ai-impact-assessments", WARN, "no active AI systems found", rel)]


@check("india-overlay", "Every India overlay requirement has a status, document and verification source", "A.5.31")
def check_india(ctx: Context) -> List[Result]:
    if not ctx.exists(SOA_INDIA):
        return [Result("india-overlay", FAIL, "India overlay is missing", SOA_INDIA)]
    results = []
    count = 0
    acts = action_ids(ctx)
    for table in md.find_tables(ctx.text(SOA_INDIA), "Ref", "Status", "Verification"):
        for row in table.rows:
            count += 1
            ref = row["Ref"]
            if not row.get("Verification"):
                results.append(Result("india-overlay", FAIL, f"{ref}: no verification source", SOA_INDIA))
            status = row.get("Status", "")
            if row.get("Applies?", "").startswith("No"):
                continue
            if status != "—" and not status.startswith(STATUS_PREFIXES):
                results.append(Result("india-overlay", FAIL, f"{ref}: invalid status '{status}'", SOA_INDIA))
            for ref_id in set(md.ACTION_RE.findall(status)) - acts:
                results.append(Result("india-overlay", FAIL, f"{ref}: action {ref_id} not in the actions register", SOA_INDIA))
    if not results:
        results.append(Result("india-overlay", PASS, f"{count} Indian legal requirements mapped with sources", SOA_INDIA))
    return results


def run_checks(ctx: Context, only: Optional[Iterable[str]] = None) -> List[Tuple[CheckInfo, List[Result]]]:
    selected = set(only) if only else None
    outcome = []
    for info in REGISTRY:
        if selected and info.id not in selected:
            continue
        try:
            results = info.func(ctx)
        except Exception as exc:  # a crashing check must not hide the others
            results = [Result(info.id, FAIL, f"check crashed: {exc.__class__.__name__}: {exc}")]
        outcome.append((info, results))
    return outcome
