# Implementation Plan — AI-Powered ISO 27001 GRC (Vardhaka Pay)

> **What this project is:** an Information Security Management System (ISMS) for a
> **fictional** Indian fintech, *Vardhaka Pay Technologies Private Limited*, built on top of the
> open-source template [kriss-b/llm-iso27001](https://github.com/kriss-b/llm-iso27001) (MIT licence)
> and operated with an AI coding agent under human review.
>
> **What this project is not:** Vardhaka Pay does not exist, and nothing here is, or claims to be,
> ISO 27001 certified. All evidence (logs, records, audit results) is **illustrative sample data**.

The earlier plan for making an exact copy of the template is kept as project history in
[history/PROJECT_PLAN.md](history/PROJECT_PLAN.md). This document replaces it.

---

## 1. Honesty and attribution rules

These rules apply to every phase and every commit.

1. **The template stays credited.** `LICENSE.md` keeps the original MIT copyright notice word for word.
   `CREDITS.md` keeps every original entry. New lines are only ever *added*.
2. **Git shows who did what.** The first commit imports the template unchanged (upstream commit
   `6507e6b`). Every later commit is a customisation, so `git diff` against the first commit shows
   exactly what was changed or added in this project.
3. **Every file has a provenance label** (see section 2).
4. **Sample evidence is labelled.** Every fictional log entry, record or audit result carries the
   label *"Illustrative sample data — fictional organisation"*.
5. **No certification claims.** Wording is always "preparing for" or "aligned with", never "certified".
6. **AI assistance is stated openly.** Every commit carries a `Co-Authored-By` line, and
   [NOTICE.md](../NOTICE.md) states who did what: Satvik Balla set the goal and rules and made the key
   decisions; the AI agent (Claude Code) proposed options and did most of the writing, research and
   coding. Phases 0–3 were reviewed one by one; Phases 4–13 were completed in one run at Satvik Balla's
   request and reviewed as a whole before publication.
7. **Legal facts come from official sources.** Indian regulatory requirements (DPDP Act 2023, DPDP
   Rules, CERT-In Directions 2022) are checked against government publications and cited.

## 2. Provenance labels

| Label | Meaning | How it is shown in the file |
|---|---|---|
| **Template** | Original llm-iso27001 file, unchanged | Changelog unchanged (`1.0 — Initial version`) |
| **Adapted** | Template file rewritten for Vardhaka Pay | New Changelog row: *"Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b)"* |
| **New** | Created in this project | Changelog starts at `1.0` with *"Created for Vardhaka Pay"* |
| **Sample data** | Fictional evidence | A note at the top: *"Illustrative sample data — fictional organisation"* |

A full per-file list will be generated from git into `CONTRIBUTIONS.md` (Phase 12).

## 3. Phase 0 decisions (approved 27 Nov 2026)

| Decision | Choice |
|---|---|
| Organisation | Vardhaka Pay Technologies Private Limited (fictional), Bengaluru, founded 2021, ~85 staff, hybrid |
| Business | GST invoicing (*Vardhaka Invoice*), payment links and UPI collection through a licensed partner payment aggregator (*Vardhaka Collect*; no card data stored), AI cash-flow forecasting and invoice extraction (*Vardhaka Insights*) for ~12,000 Indian MSMEs |
| Technology | AWS Mumbai (primary) and Hyderabad (disaster recovery); ECS, RDS PostgreSQL, S3, KMS, CloudTrail, GuardDuty; Google Workspace SSO with MFA; GitHub and GitHub Actions; MDM-managed MacBooks; Slack, Jira; in-house forecasting model and a third-party LLM via AWS |
| ISMS scope | Platform (web, mobile, APIs), AWS environment, corporate IT and SaaS, Bengaluru office, all staff and contractors. Excluded: physical data centres (AWS shared responsibility) and card data (handled by the partner aggregator) |
| Frameworks | ISO 27001 (core); ISO 42001 (adapt); new India overlay for DPDP Act 2023 and CERT-In Directions 2022; NIS 2, EN 18286 and AIUC-1 kept as template and marked not applicable |
| Risk appetite | Very low for customer-data breaches, payment integrity and regulatory breaches; moderate for short outages of non-payment features |
| Extras | Python validation script and a GitHub Actions workflow |
| Review pace | Phases 0–3: stop after every phase for review and approval. Changed on 2026-11-27 at Satvik Balla's request: Phases 4–13 completed in one run under this plan, followed by a pre-publication review before upload |

## 4. Phases

| # | Phase | Main output | Status |
|---|---|---|---|
| 0 | Decisions | Organisation, scope, frameworks, risk appetite | ✅ Done |
| 1 | Start the repository | Fresh git history; template imported unchanged and verified identical; this plan | ✅ Done |
| 2 | Attribution | `LICENSE.md` (one added line), `CREDITS.md` (one added row), `NOTICE.md`, new `README.md` | ✅ Done |
| 3 | Organisation context | ACME CORP replaced; ISMS policy and roles rewritten for Vardhaka Pay | ✅ Done |
| 4 | Risk management | Risk method tuned to the risk appetite; new risk register; actions from risk treatment | ✅ Done |
| 5 | Registers | Assets, suppliers, AI systems, emergency contacts, security feeds | ✅ Done |
| 6 | Policies and procedures | All policies tailored to the stack; key ones rewritten in depth; procedures aligned | ✅ Done |
| 7 | Control mapping | All 93 Annex A controls assessed in the Statement of Applicability | ✅ Done |
| 8 | Evidence examples | Sample log entries and records (incident, management review, internal audit, supplier review) | ✅ Done |
| 9 | Overlays | ISO 42001 adapted; India overlay (DPDP Act, CERT-In); other overlays marked not applicable | ✅ Done |
| 10 | Validation tooling | `scripts/validate.py` and a GitHub Actions workflow | ✅ Done |
| 11 | Run the ISMS | Document checks run with the AI agent; results recorded | ✅ Done |
| 12 | Documentation | `CONTRIBUTIONS.md`, architecture notes, learning guide, interview preparation | ✅ Done |
| 13 | Final validation and upload | All checks pass; push to GitHub after explicit approval | ✅ Done — published 2026-11-27 with explicit approval; public clone passed 22 checks and 13 tests; first GitHub Actions run succeeded |

### Pending items carried forward

| Item | Raised in | Resolve in |
|---|---|---|
| ~~Link the ISMS Policy's "India regulatory overlay" sentence to the overlay~~ ✅ resolved | Phase 3 | Phase 9 |
| ~~Align procedure thresholds (patch SLA, backup tests, training deadline) with the FY 2026-27 objectives in the ISMS Policy~~ ✅ resolved | Phase 3 | Phase 6 |
| ~~Fully adapt the AIMS Policy~~ ✅ resolved | Phase 3 | Phase 9 |
| ~~Rewrite the example incident report as labelled sample data~~ ✅ resolved: template example kept as a labelled reference; Vardhaka Pay sample incidents added | Phase 3 | Phase 8 |
| ~~Complete AI impact assessments for AI-001 to AI-003~~ ✅ resolved | Phase 5 | Phase 9 |
| Confirm the Data Protection Board's breach-intimation channel from an official source — not available from an official source yet; tracked as ACT-029 (sample organisation action) | Phase 5 | Open (ACT-029) |

## 5. Validation (run at the end of every phase)

- The template import is identical to upstream `6507e6b` (git tree hash comparison).
- No broken internal links.
- The Statement of Applicability lists all 93 Annex A controls.
- `LICENSE.md` still contains the original MIT notice; `CREDITS.md` still contains every original row.
- From Phase 10: `python scripts/validate.py --today 2026-11-27` passes (22 checks) and `python -m unittest discover -s tests` passes (13 tests), locally and in GitHub Actions.

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | 2026-11-27 | Satvik Balla | Satvik Balla | Created for Vardhaka Pay: Phase 0 decisions, honesty rules, provenance labels and phases |
| 1.1 | 2026-11-27 | Satvik Balla | Satvik Balla | Phases 1 and 2 marked done |
| 1.2 | 2026-11-27 | Satvik Balla | Satvik Balla | Phase 3 marked done; pending items table added |
| 1.3 | 2026-11-27 | Satvik Balla | Satvik Balla (pre-publication review) | Phase statuses updated through Phase 13; review pace change recorded; roles of Satvik Balla and the AI agent stated accurately |
| 1.4 | 2026-11-27 | Satvik Balla | Satvik Balla | Phase 13 marked done after publication and public verification |
