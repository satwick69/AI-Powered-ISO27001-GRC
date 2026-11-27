# AI-Powered ISO 27001 GRC — Vardhaka Pay ISMS

An **Information Security Management System (ISMS)** for a **fictional** Indian fintech,
*Vardhaka Pay Technologies Private Limited*, written as plain markdown in git and operated
with an AI coding agent under human review.

It is built on the open-source template [kriss-b/llm-iso27001](https://github.com/kriss-b/llm-iso27001)
(MIT) and customised by **Satvik Balla**. See [NOTICE.md](NOTICE.md) for exactly what comes from the
template and what was added in this project.

> **Important**
> - Vardhaka Pay is **fictional**. All evidence (logs, records, audit results) is **illustrative sample data**.
> - This ISMS is **not ISO 27001 certified** and does not claim to be. It is a learning and portfolio project.

---

## What is an ISMS? (in one minute)

ISO 27001 is the international standard for managing information security. To follow it, a company
keeps an ISMS: a connected set of **rules** (policies), **how-to steps** (procedures), **lists**
(registers), **diaries** (logs), **risk decisions**, and **checks** that prove the rules are really
followed. The **Statement of Applicability (SoA)** is the master index: for each of the 93 Annex A
security controls it says whether the control applies, why, its status, and which document covers it.

Because everything here is markdown in git, an AI agent can read the whole ISMS, follow the rules in
[AGENTS.md](AGENTS.md), update documents, and run the checks — while git keeps an audit trail of
every change for a human to review.

## The organisation (fictional)

| | |
|---|---|
| Company | Vardhaka Pay Technologies Private Limited — Bengaluru, India, founded 2021, about 85 staff |
| Business | GST invoicing, payment links and UPI collection through a licensed partner payment aggregator (no card data stored), and AI cash-flow insights for about 12,000 Indian MSMEs |
| Technology | AWS Mumbai and Hyderabad, Google Workspace with SSO and MFA, GitHub and GitHub Actions, managed MacBooks, an in-house forecasting model and a third-party LLM |
| Frameworks | ISO 27001 (core), ISO 42001 (AI), India's DPDP Act 2023 and CERT-In Directions 2022 ([India overlay](india/statement_of_applicability_india.md)) |
| Goal | Preparing for ISO 27001 — **not certified** |

The full decisions are recorded in [docs/IMPLEMENTATION_PLAN.md](docs/IMPLEMENTATION_PLAN.md).

## Project status

This project is being built in phases. Each phase is reviewed and approved before the next starts.

| Phase | Status |
|---|---|
| 0–1 Decisions, repository, template import | ✅ Done |
| 2 Attribution (this README, NOTICE, LICENSE, CREDITS) | ✅ Done |
| 3 Organisation context (ISMS policy, roles, company name everywhere) | ✅ Done |
| 4 Risk management (appetite, method, 21 risks, treatment actions) | ✅ Done |
| 5 Registers (assets, suppliers, AI systems, emergency contacts, security feeds) | ✅ Done |
| 6 Policies, procedures and incident documents (all 26 policies, 9 procedures, 3 incident documents) | ✅ Done |
| 7 Control mapping (all clauses and 93 Annex A controls assessed: 67 implemented, 26 partial with actions) | ✅ Done |
| 8 Sample evidence (logs, audit, management review, incidents, supplier reviews — all labelled as illustrative) | ✅ Done |
| 9 Overlays: ISO 42001 adapted (3 AI impact assessments); new India overlay (CERT-In Directions, DPDP Act and Rules); EU overlays marked not applicable | ✅ Done |
| 10 Python validation tool (22 checks, 13 unit tests) and GitHub Actions | ✅ Done |
| 11 ISMS operated: all 55 checks run by the AI agent (33 pass, 1 honest fail, 18 need real systems, 3 not applicable) | ✅ Done |
| 12–13 Documentation, final validation | ⬜ Planned |

The template's placeholder company (ACME CORP) has been replaced everywhere. The [ISMS Policy](policies/isms_policy.md) and [Roles and Responsibilities Policy](policies/roles_and_responsibilities_policy.md) are fully written for Vardhaka Pay; the other documents are adapted in later phases.

## Repository structure

| Path | Contents | Origin |
|---|---|---|
| `policies/` | Information security policies — the rules | Template, to be adapted |
| `procedures/` | Step-by-step procedures, plans and templates | Template, to be adapted |
| `risks/` | Risk assessment procedure and risk register | Template, to be adapted |
| `incidents/` | Incident response plan, report template and log | Template, to be adapted |
| `run/` | Living evidence: registers, logs and records | Template, to be adapted |
| `checks/` | Compliance checks, one per control where relevant | Template |
| `statement_of_applicability.md` | Master index of all clauses and 93 Annex A controls | Template, to be adapted |
| `iso42001/` | ISO 42001 AI management overlay | Template, adapted |
| `en18286/`, `nis2/`, `aiuc-1/` | EU and AI-agent overlays — not applicable to Vardhaka Pay; kept with an applicability note | Template |
| `india/` | India regulatory overlay: CERT-In Directions, DPDP Act and Rules, with sources and checks | New |
| `skills/`, `AGENTS.md`, `plugin.json` | Instructions that let an AI agent operate the ISMS | Template |
| `docs/` | Implementation plan and project history | New |
| `NOTICE.md`, `README.md` | Attribution and this overview | New |
| `scripts/`, `tests/`, `.github/workflows/` | Python validation tool, its unit tests, and the GitHub Actions workflow | New |

## How to use it

```bash
git clone https://github.com/satwick69/AI-Powered-ISO27001-GRC.git
cd AI-Powered-ISO27001-GRC
claude   # or another AI coding agent
```

Example prompts (read-only):

> Read the whole repository and explain what it contains. Do not change any files.

> Run the check in checks/clause_07_05_documentation_links_integrity_check.md and report the result. Do not change any files.

## Credits and licence

- Template: [kriss-b/llm-iso27001](https://github.com/kriss-b/llm-iso27001) — Copyright (c) 2026 llm-iso27001 contributors, MIT.
- Modifications: Copyright (c) 2026 Satvik Balla, MIT. See [LICENSE.md](LICENSE.md).
- Third-party sources and tools, including AGPL-3.0 control descriptions from CISO Assistant: see [CREDITS.md](CREDITS.md).
- Built with an AI coding agent (Claude Code) under the author's direction and review — see [NOTICE.md](NOTICE.md).
