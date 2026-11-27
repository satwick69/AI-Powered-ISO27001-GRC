# Architecture

How the Vardhaka Pay ISMS repository is built, how its parts depend on each other, and how it is checked automatically.

> Vardhaka Pay is a fictional company; the ISMS is a portfolio project and is not certified.

---

## 1. The big picture

The ISMS is **documents + evidence + automation**, all in one git repository:

```
                 ┌──────────────────────────────────────────────┐
                 │  Governance: ISMS Policy (Clauses 4–10)      │
                 │  scope · objectives · roles · risk appetite  │
                 └───────────────┬──────────────────────────────┘
                                 │ sets the rules for
        ┌────────────────────────┼─────────────────────────────┐
        ▼                        ▼                             ▼
 Risk management          Policies (26)                 Overlays
 risk method              access, crypto, cloud,        ISO 42001 (AI)
 risk register  ───────►  incidents, suppliers ...      India (CERT-In, DPDP)
 (VP-RISK-001..021)             │                       EU overlays (not applicable)
        │ cites controls        │ implemented by
        ▼                       ▼
 Statement of            Procedures & plans (9)  ──►  Templates  ──►  Records
 Applicability           backup, patching, BCP,       NDA, incident     run/records/
 93 Annex A controls     DR, training, on/offboarding report, reviews
 status + documents ◄───────────────────────────────────────────┐
        │ partial controls name                                  │ indexed by
        ▼                                                         │
 Actions register (ACT-001..029) ◄── audits, incidents,      Registers & logs
                                     management review        run/registers, run/logs
                                                                    │ read by
                                                                    ▼
                         Checks (55 agent-run) + scripts/validate.py (22 automated)
                                                                    │
                                                                    ▼
                                         GitHub Actions on every change + weekly
```

**Why markdown in git?** Every document is plain text, so a person can read it, an AI agent can edit it, and git records who changed what and when. Git *is* the audit trail (see [AGENTS.md](../AGENTS.md)).

---

## 2. The document chain

The file-name suffix says what each document is, and the types link in a chain (from the template's [AGENTS.md](../AGENTS.md)):

| Step | Suffix | Example in this repository | Answers the question |
|------|--------|----------------------------|----------------------|
| Policy | `_policy` | [access_control_policy.md](../policies/access_control_policy.md) | What are the rules? |
| Procedure / plan | `_procedure`, `_plan` | [backup_procedure.md](../procedures/backup_procedure.md) | How do we follow them? |
| Template | `_template` | [incident_report_template.md](../incidents/incident_report_template.md) | What do we write down? |
| Record | (by subject) | [inc_2026_002_merchant_account_takeover.md](../run/records/inc_2026_002_merchant_account_takeover.md) | What happened this time? |
| Register / log | `_register`, `_log` | [incidents_log.md](../incidents/incidents_log.md) | What is the current list / history? |
| Check | `_check` | [a08_13_backup_completion_check.md](../checks/a08_13_backup_completion_check.md) | Is the control really working? |

Example: the **backup** control (A.8.13) runs through the whole chain — the [Operations Security Policy](../policies/operations_security_policy.md) requires backups → the [Backup Procedure](../procedures/backup_procedure.md) names each backup type and its restore-test frequency → tests are recorded in the [Backup Restore Test Log](../run/logs/backup_restore_test_log.md) → the check `a08_13` and the validator's `evidence-backups` rule read the frequency **from the procedure** and the dates **from the log** → the [SoA](../statement_of_applicability.md) row for A.8.13 links the documents and names ACT-010 for the remaining gap.

---

## 3. How consistency is kept

Four links hold the ISMS together; the validator checks each one on every change.

| Link | Rule | Checked by |
|------|------|------------|
| Risk → control | Every Mitigate risk cites Annex A controls that exist in the right SoA (`A.8.5`, `42001:A.6.2.4`) | `risk-treatment` (automates template check clause_08_03) |
| Control → risk | A control is justified as "Risk" only if a risk cites it — derived, never typed by hand | `risk-treatment` |
| Gap → action | Every ⚠️ partially implemented control names an open action; every open risk treatment has an action | `soa-27001`, `soa-42001`, `risk-register` |
| Requirement → evidence | Frequencies are read from policies and procedures; dates are read from logs and records | `evidence-*` checks |

Because the "Risk" justification is derived from the register, the SoA and the risk register cannot drift apart without the build failing.

---

## 4. Overlays

Other frameworks are added as **overlays**: each has its own SoA and checks, adds only what is extra, and links back to the ISO 27001 documents.

| Overlay | Status for Vardhaka Pay | What it adds |
|---------|-------------------------|--------------|
| [`iso42001/`](../iso42001/) | Adapted | AI policy, AI impact assessments, AI SoA (38 controls) |
| [`india/`](../india/) | New | CERT-In Directions, DPDP Act and Rules, transitional law, RBI requirements by contract — each row with a verification level |
| `en18286/`, `nis2/`, `aiuc-1/` | Not applicable | Kept unchanged with a note explaining why (no EU market, no AI agents) |

---

## 5. Automation

### 5.1 `scripts/validate.py`

```
scripts/
├── validate.py                 command-line entry point (exit code 1 on failure)
├── generate_contributions.py   writes CONTRIBUTIONS.md from git
└── isms_validator/
    ├── markdown.py             parses tables, Changelogs, links, dates, frequencies
    ├── checks.py               22 registered checks, each tagged with an ISO reference
    └── report.py               text, JSON and GitHub Markdown output
tests/
└── test_validator.py           13 unit and integration tests
```

Design choices:
- **Standard library only** — nothing to install; runs on any machine with Python 3.9+.
- **Reads requirements from the documents** — changing "quarterly" to "monthly" in a policy changes what is checked, with no code change.
- **Each check is independent** — one crashing check is reported as a failure without hiding the others.
- **Provenance from git** — the first commit is the unchanged template, so the tool can prove that template Changelog rows and credits were kept.

### 5.2 GitHub Actions ([validate.yml](../.github/workflows/validate.yml))

| Job | When | Date used | Blocks the change? |
|-----|------|-----------|--------------------|
| `validate` | Every push and pull request | `ISMS_AS_OF_DATE` (2026-11-27), the date the sample evidence describes | Yes |
| `freshness` | Weekly (Monday 09:00 IST) and on demand | Today | No — informational |

The split exists because the sample evidence is frozen in time: with the real date, actions would become "overdue" even though nothing changed. The `freshness` job shows what a real, living ISMS would have to do next.

### 5.3 The AI agent

The 55 files in the `checks/` folders are instructions written for an AI agent. [AGENTS.md](../AGENTS.md) and [SKILL.md](../skills/operate-isms/SKILL.md) tell the agent how to operate the ISMS. The agent runs document checks by reading the files they name; the validator automates the ones that are mechanical. The results of the first full run are in [compliance_check_run_2026_11_27.md](../run/records/compliance_check_run_2026_11_27.md).

---

## 6. The fictional company's systems (for context)

The documents describe this (fictional) environment:

```
 Merchants (web / Android / iOS)
        │ HTTPS (TLS 1.2+), AWS WAF
        ▼
 AWS ap-south-1 Mumbai ─ 3 Availability Zones
   ├─ Load balancer → ECS containers (API, workers, invoice extraction service)
   ├─ RDS PostgreSQL (Multi-AZ, KMS encryption, field-level encryption for bank accounts)
   ├─ S3 (invoices, files; Block Public Access; replication →)
   ├─ Amazon Bedrock (third-party LLM, AI-002) · SageMaker (forecast model, AI-001)
   └─ CloudTrail, GuardDuty, Security Hub → log archive account (1 year, Object Lock)
        │ snapshots and S3 replication
        ▼
 AWS ap-south-2 Hyderabad ─ disaster recovery site (rebuilt with Terraform)

 Partner payment aggregator (RBI-authorised) ⇄ webhooks (signed) ⇄ Vardhaka Collect
 Staff: Google Workspace SSO + MFA · Jamf-managed MacBooks · GitHub + GitHub Actions
```

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | 2026-11-27 | Satvik Balla | Pending review by Satvik Balla | Created by the AI agent: architecture, document chain, consistency rules, overlays, automation and fictional system context |
