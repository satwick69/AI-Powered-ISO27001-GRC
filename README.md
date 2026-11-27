# AI-Powered ISO 27001 GRC — Vardhaka Pay ISMS

[![ISMS validation](https://github.com/satwick69/AI-Powered-ISO27001-GRC/actions/workflows/validate.yml/badge.svg)](https://github.com/satwick69/AI-Powered-ISO27001-GRC/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE.md)

An **Information Security Management System (ISMS)** for a **fictional** Indian fintech, *Vardhaka Pay Technologies Private Limited*. It is written as plain markdown in git, operated with an AI coding agent under human review, and validated automatically by a Python tool in GitHub Actions.

It is built on the open-source template [kriss-b/llm-iso27001](https://github.com/kriss-b/llm-iso27001) (MIT) and customised by **Satvik Balla**. [NOTICE.md](NOTICE.md) explains what comes from the template and what was added; [CONTRIBUTIONS.md](CONTRIBUTIONS.md), generated from git, lists every file as Template, Adapted or New.

> **Important**
> - Vardhaka Pay is **fictional**. All evidence (logs, records, audit results) is **illustrative sample data** and is labelled as such.
> - This ISMS is **not ISO 27001 certified** and does not claim to be. It is a learning and portfolio project.

---

## What is an ISMS? (in one minute)

ISO 27001 is the international standard for managing information security. To follow it, a company keeps an ISMS: a connected set of **rules** (policies), **how-to steps** (procedures), **lists** (registers), **diaries** (logs), **risk decisions**, and **checks** that prove the rules are really followed. The **Statement of Applicability (SoA)** is the master index: for each of the 93 Annex A security controls it says whether the control applies, why, its status, and which document covers it.

Because everything is markdown in git, an AI agent can read the whole ISMS, follow the rules in [AGENTS.md](AGENTS.md), update documents and run checks — while git keeps an audit trail of every change for a human to review. New to these words? Start with the [Learning Guide](docs/learning_guide.md).

## The organisation (fictional)

| | |
|---|---|
| Company | Vardhaka Pay Technologies Private Limited — Bengaluru, India, founded 2021, about 85 staff |
| Business | GST invoicing, payment links and UPI collection through a licensed partner payment aggregator (no card data stored), and AI cash-flow insights for about 12,000 Indian MSMEs |
| Technology | AWS Mumbai and Hyderabad, Google Workspace with SSO and MFA, GitHub and GitHub Actions, managed MacBooks, an in-house forecasting model and a third-party LLM |
| Frameworks | ISO 27001 (core), ISO 42001 (AI), India's DPDP Act 2023 and CERT-In Directions 2022 ([India overlay](india/statement_of_applicability_india.md)) |
| Goal | Preparing for ISO 27001 — **not certified** |

## What was built

| Area | Result |
|------|--------|
| Governance | [ISMS Policy](policies/isms_policy.md) with 10 measurable FY 2026-27 objectives, justified scope, Indian interested parties; [roles](policies/roles_and_responsibilities_policy.md) with deputies, RACI and segregation of duties |
| Risk management | Fintech risk method and appetite; [21 risks](risks/risks_register.md) using all four treatments; [29 tracked actions](run/registers/actions_register.md) |
| Policies and procedures | All 26 policies and 9 procedures/plans adapted to Vardhaka Pay's stack and Indian law; incident response with the CERT-In 6-hour clock |
| Control mapping | [SoA](statement_of_applicability.md): all 93 Annex A controls assessed — 67 implemented, 26 partially implemented, each with its closing action |
| Evidence (sample) | Registers, logs, a [management review](run/records/management_review_2026_05.md), an [internal audit](run/records/internal_audit_2026_10.md), [incidents](incidents/incidents_log.md), supplier reviews |
| AI governance | [ISO 42001 policy](iso42001/policies/aims_policy.md), three [AI impact assessments](run/registers/ai_systems_register.md), ISO 42001 SoA (38 controls) |
| Indian law | New [India overlay](india/statement_of_applicability_india.md): CERT-In Directions (checked against the official text), DPDP Act (gazette text), DPDP Rules 2025 (secondary sources), each row labelled with its verification level |
| Automation | [`scripts/validate.py`](scripts/validate.py): 22 checks mapped to ISO clauses, 13 unit tests, [GitHub Actions](.github/workflows/validate.yml) on every change |
| Operation | All 55 agent-run checks executed: [results](run/records/compliance_check_run_2026_11_27.md) — 33 pass, 1 honest fail, 18 need real systems, 3 not applicable |

## Quick start

```bash
git clone https://github.com/satwick69/AI-Powered-ISO27001-GRC.git
cd AI-Powered-ISO27001-GRC

python scripts/validate.py --today 2026-11-27     # run all 22 checks (Python 3.9+, no installs)
python scripts/validate.py --list                 # what each check does and its ISO reference
python -m unittest discover -s tests -v           # unit and integration tests
```

`--today 2026-11-27` evaluates evidence as of the date the sample data describes. Without it, the checks use today's date and will show which evidence would be due — see [Architecture, section 5.2](docs/architecture.md).

Operate the ISMS with an AI agent:

```bash
claude   # or another AI coding agent
```

> Run the check in checks/clause_08_03_risk_treatment_check.md and report the result. Do not change any files.

> What should Vardhaka Pay do next to improve its ISMS?

## Repository structure

| Path | Contents | Origin |
|---|---|---|
| `policies/` | 26 information security policies — the rules | Template, adapted |
| `procedures/` | Procedures, plans and templates | Template, adapted |
| `risks/` | Risk assessment procedure and risk register | Template, adapted |
| `incidents/` | Incident response plan, report template and log | Template, adapted |
| `run/` | Evidence: registers, logs and records (sample data) | Template, adapted + new records |
| `checks/` | Agent-run compliance checks, one per control where relevant | Template |
| `statement_of_applicability.md` | Master index of all clauses and 93 Annex A controls | Template, adapted |
| `iso42001/` | ISO 42001 AI management overlay | Template, adapted |
| `india/` | India regulatory overlay with sources and checks | New |
| `en18286/`, `nis2/`, `aiuc-1/` | EU and AI-agent overlays — not applicable; kept with an applicability note | Template |
| `scripts/`, `tests/`, `.github/workflows/` | Python validation tool, tests and CI | New |
| `docs/` | Plan, architecture, learning guide, interview preparation, project history | New |
| `skills/`, `AGENTS.md`, `plugin.json` | Instructions that let an AI agent operate the ISMS | Template |

## Documentation

- [Architecture](docs/architecture.md) — how the documents, registers, checks and automation fit together.
- [Learning Guide](docs/learning_guide.md) — GRC, ISO 27001, Indian law and AI governance in simple English.
- [Interview Preparation](docs/interview_prep.md) — honest pitch, demo script and likely questions.
- [Implementation Plan](docs/IMPLEMENTATION_PLAN.md) — phases, decisions and honesty rules.

## Credits and licence

- Template: [kriss-b/llm-iso27001](https://github.com/kriss-b/llm-iso27001) — Copyright (c) 2026 llm-iso27001 contributors, MIT. The template's original README is in the first commit of this repository.
- Modifications: Copyright (c) 2026 Satvik Balla, MIT. See [LICENSE.md](LICENSE.md).
- Third-party sources and tools, including AGPL-3.0 control descriptions from CISO Assistant: see [CREDITS.md](CREDITS.md).
- Built with an AI coding agent (Claude Code) under the author's direction and review — see [NOTICE.md](NOTICE.md).
