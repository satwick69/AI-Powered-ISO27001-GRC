"""Unit and integration tests for scripts/isms_validator.

Run with:  python -m unittest discover -s tests -v
"""

from __future__ import annotations

import datetime as dt
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))

from isms_validator import markdown as md  # noqa: E402
from isms_validator.checks import (  # noqa: E402
    FAIL, PASS, Context, check_actions, check_certification_claims, check_links,
    check_naming, check_risk_register, check_sample_labels, run_checks,
)
from isms_validator.report import as_json, as_markdown, overall  # noqa: E402

TODAY = dt.date(2026, 11, 27)


class FakeRepo:
    """A throw-away repository folder for testing one rule at a time."""

    def __init__(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)

    def write(self, rel: str, content: str) -> None:
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(textwrap.dedent(content).lstrip(), encoding="utf-8")

    def context(self, today: dt.date = TODAY) -> Context:
        return Context(root=self.root, today=today)

    def close(self) -> None:
        self._tmp.cleanup()


class MarkdownTests(unittest.TestCase):
    def test_tables_are_parsed_with_clean_headers(self):
        text = "| **Risk ID** | Owner |\n|---|---|\n| VP-RISK-001 | CTO |\n"
        table = md.find_table(text, "Risk ID")
        self.assertIsNotNone(table)
        self.assertEqual(table.rows, [{"Risk ID": "VP-RISK-001", "Owner": "CTO"}])

    def test_section_and_changelog(self):
        text = "# Doc\n\n## Changelog\n\n| Version | Date | Owner | Approver | Changes |\n|-|-|-|-|-|\n"
        self.assertEqual(md.changelog_rows(text), [])  # separator needs 3 dashes
        text = text.replace("|-|-|-|-|-|", "|---|---|---|---|---|") + "| 1.0 | TBD | CTO | CEO | Initial |\n"
        self.assertEqual(len(md.changelog_rows(text)), 1)

    def test_frequency_days(self):
        cases = {
            "Quarterly": 92, "Every quarter (3 months)": 93, "Every 6 months": 184,
            "Every 12 months": 367, "Annual": 366, "Annual or upon significant change": 366,
            "Within 30 days of joining": None,
        }
        for text, expected in cases.items():
            with self.subTest(text=text):
                self.assertEqual(md.frequency_days(text), expected)

    def test_parse_date_and_links(self):
        self.assertEqual(md.parse_date("Closed 2026-10-20"), dt.date(2026, 10, 20))
        self.assertIsNone(md.parse_date("TBD"))
        self.assertEqual(md.relative_links("[a](x.md) [b](https://e.com) [c](#top)"), ["x.md"])


class RuleTests(unittest.TestCase):
    def setUp(self):
        self.repo = FakeRepo()

    def tearDown(self):
        self.repo.close()

    def test_broken_link_fails(self):
        self.repo.write("a.md", "[ok](b.md) [missing](nope.md)")
        self.repo.write("b.md", "# B")
        results = check_links(self.repo.context())
        self.assertEqual(overall(results), FAIL)
        self.assertIn("nope.md", results[0].message)

    def test_naming_convention(self):
        self.repo.write("policies/good_policy.md", "x")
        self.repo.write("policies/bad_document.md", "x")
        results = check_naming(self.repo.context())
        self.assertEqual([r.path for r in results if r.status == FAIL], ["policies/bad_document.md"])

    def _write_registers(self, level: str, action_due: str, action_status: str):
        self.repo.write("risks/risks_register.md", f"""
            | Risk ID | Likelihood | Impact | Risk Level | Treatment option | Treatment controls | Treatment rationale | Residual Risk | Owner | Status |
            |---|---|---|---|---|---|---|---|---|---|
            | VP-RISK-001 | Medium | High | {level} | Mitigate | A.8.5 | See ACT-001 | Low | CTO | In Progress |
            """)
        self.repo.write("run/registers/actions_register.md", f"""
            | Action ID | Source | Description | Owner | Due date | Status | Notes |
            |---|---|---|---|---|---|---|
            | ACT-001 | Risk treatment | Do it | CTO | {action_due} | {action_status} | — |
            """)

    def test_risk_level_must_follow_matrix(self):
        self._write_registers("High", "2027-01-31", "Open")
        self.assertEqual(overall(check_risk_register(self.repo.context())), PASS)
        self._write_registers("Low", "2027-01-31", "Open")
        results = check_risk_register(self.repo.context())
        self.assertEqual(overall(results), FAIL)
        self.assertIn("level should be High", results[0].message)

    def test_overdue_action_fails_unless_closed(self):
        self._write_registers("High", "2026-10-01", "Open")
        self.assertEqual(overall(check_actions(self.repo.context())), FAIL)
        self._write_registers("High", "2026-10-01", "Closed")
        self.assertEqual(overall(check_actions(self.repo.context())), PASS)

    def test_certification_claims(self):
        self.repo.write("README.md", "This ISMS is not ISO 27001 certified.")
        self.repo.write("NOTICE.md", "Vardhaka Pay is not ISO 27001 certified.")
        self.repo.write("ok.md", "This report does not mean that Vardhaka Pay is certified.")
        self.assertEqual(overall(check_certification_claims(self.repo.context())), PASS)
        self.repo.write("bad.md", "Since 2026, Vardhaka Pay is ISO 27001 certified.")
        results = check_certification_claims(self.repo.context())
        self.assertEqual([r.path for r in results if r.status == FAIL], ["bad.md"])

    def test_sample_data_must_be_labelled(self):
        self.repo.write("risks/risks_register.md", "> Fictional organisation.")
        self.repo.write("incidents/incidents_log.md", "> Illustrative sample data — fictional organisation.")
        self.repo.write("run/logs/training_log.md", "| Date |\n|---|\n| 2026-01-01 |")
        results = check_sample_labels(self.repo.context())
        self.assertEqual([r.path for r in results if r.status == FAIL], ["run/logs/training_log.md"])


class RepositoryIntegrationTests(unittest.TestCase):
    """Run every check against this repository."""

    def test_repository_passes_all_checks(self):
        outcome = run_checks(Context(root=REPO, today=TODAY))
        failures = [f"{info.id}: {r.message} [{r.path}]" for info, results in outcome for r in results if r.status == FAIL]
        self.assertEqual(failures, [], "\n" + "\n".join(failures))

    def test_stale_evidence_is_detected_in_the_future(self):
        outcome = run_checks(Context(root=REPO, today=dt.date(2028, 1, 1)), ["evidence-backups", "actions"])
        self.assertTrue(all(overall(results) == FAIL for _, results in outcome))

    def test_reports_render(self):
        outcome = run_checks(Context(root=REPO, today=TODAY), ["links"])
        self.assertIn("ISMS validation report", as_markdown(outcome, "2026-11-27"))
        self.assertIn('"id": "links"', as_json(outcome, "2026-11-27"))


if __name__ == "__main__":
    unittest.main()
