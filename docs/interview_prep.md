# Interview Preparation

How to present and explain this project honestly and confidently.

---

## 1. The honest one-line description

> "I directed an AI coding agent, Claude Code, to turn an open-source ISO 27001 template into a complete ISMS for a fictional Indian fintech — risk assessment, a 93-control Statement of Applicability, Indian regulatory mapping for CERT-In and the DPDP Act, ISO 42001 AI governance — plus a Python tool that validates the whole ISMS in GitHub Actions on every change. I set the goal, the ground rules and the key decisions; the agent did most of the writing and coding; I reviewed the setup phases one by one and the finished project as a whole, and I can explain how every part works."

Only say the last part once it is true: read the key documents (ISMS Policy, risk register, SoA, India overlay, `scripts/isms_validator/checks.py`) before the interview.

Always say three things clearly:
1. **It started from a template** — [kriss-b/llm-iso27001](https://github.com/kriss-b/llm-iso27001) (MIT). The first commit is the unchanged template; [CONTRIBUTIONS.md](../CONTRIBUTIONS.md) is generated from git and shows exactly what is template, adapted or new.
2. **The company and evidence are fictional** — every log and record is labelled "Illustrative sample data".
3. **Nothing is certified** — it is an ISMS in implementation, with an honest gap assessment (67 controls implemented, 26 partial, each with an action).

---

## 2. The 2-minute walkthrough

1. **Context (20 s)** — Vardhaka Pay: GST invoicing, UPI collections through a licensed payment aggregator (so no card data), and AI features, for 12,000 MSMEs; AWS Mumbai and Hyderabad. Risk appetite is very low for customer data, payments and regulatory risk.
2. **Risk (20 s)** — 21 risks; the top one is merchant account takeover by SIM swap leading to payout redirection. All four treatment options are used: Mitigate, Accept (office flooding), Transfer (cyber insurance), Avoid (never storing card numbers).
3. **Controls (20 s)** — the SoA assesses all 93 Annex A controls. "Risk" justifications are derived from the risk register, so they cannot drift apart.
4. **Indian law (20 s)** — CERT-In 6-hour reporting, 180-day logs in India, NIC/NPL clock sync; the DPDP Act and Rules with the 13 May 2027 start date. Each row says whether it was checked against the official text or secondary sources.
5. **Evidence (20 s)** — an internal audit with a minor nonconformity, a management review, an account-takeover incident reported to CERT-In in 4 h 10 min, an AI incident.
6. **Automation (20 s)** — `validate.py` runs 22 checks mapped to ISO clauses; GitHub Actions runs it on every push; a weekly job shows what would become overdue.

---

## 3. Live demo script (5 minutes)

```bash
git clone https://github.com/satwick69/AI-Powered-ISO27001-GRC.git
cd AI-Powered-ISO27001-GRC

# 1. Everything consistent as of the sample-data date
python scripts/validate.py --today 2026-11-27

# 2. Show one check in detail
python scripts/validate.py --today 2026-11-27 --only risk-treatment evidence-backups --verbose

# 3. Show that the checks detect stale evidence when time passes
python scripts/validate.py --today 2027-06-01 --only actions evidence-backups

# 4. Unit tests
python -m unittest discover -s tests -v

# 5. Provenance: what changed since the template?
git log --oneline
git diff --stat $(git rev-list --max-parents=0 HEAD) HEAD
```

Then open, in this order: the [risk register](../risks/risks_register.md) (VP-RISK-001) → the [SoA](../statement_of_applicability.md) row A.8.5 → [ACT-001](../run/registers/actions_register.md) → [INC-2026-002](../run/records/inc_2026_002_merchant_account_takeover.md). This shows one risk followed from identification to control, action and a real-world incident.

Optional: break something live. Change a risk's level from High to Low, run `python scripts/validate.py --today 2026-11-27 --only risk-register`, show the failure, then undo with `git checkout -- risks/risks_register.md`.

---

## 4. Likely questions and good answers

**What is the difference between ISO 27001 clauses and Annex A?**
Clauses 4–10 are mandatory management requirements (context, leadership, planning, support, operation, performance evaluation, improvement). Annex A is a reference list of 93 controls; you decide which apply through risk assessment and record the decision in the Statement of Applicability.

**How did you decide control applicability?**
All 93 apply. Each control has a justification: Risk (derived from the register), Legal, Contractual, Business or Baseline. Physical controls apply to the office; their data-centre side is AWS's under shared responsibility, which I explain instead of excluding the controls.

**Walk me through your risk method.**
Three-level likelihood and impact, with impact scales written for a fintech (INR losses, number of people affected, payout integrity, outage hours, regulatory deadlines). A 3×3 matrix gives the level. The appetite decides: in very-low-appetite categories even Medium risks must be treated, and only the CEO can accept a High risk.

**Give an example of a risk you treated.**
VP-RISK-001, account takeover. Likelihood High (SIM swap is common in India), impact High (diverted payouts). Controls A.5.17, A.8.5, A.8.16; action ACT-001 adds device binding and anomaly alerts. INC-2026-002 shows the alert stopping a ₹1.8 lakh payout, and its lessons re-prioritised the actions.

**What does CERT-In require?**
From the Directions of 28 April 2022: report the incident types in Annexure I within 6 hours of noticing them; keep logs of all ICT systems for a rolling 180 days within India; sync clocks to NIC/NPL or traceable sources; name a Point of Contact. I read the official PDF and FAQ — for example, the FAQ says logs may also be kept abroad if they can be produced in reasonable time.

**How does the DPDP Act affect this company?**
Vardhaka Pay is a Data Fiduciary for merchant data and a Data Processor for the buyers named on merchants' invoices. Key duties: notice and consent, reasonable security safeguards, breach intimation to the Data Protection Board and affected people, erasure, grievance redressal. Most duties start on 13 May 2027; until then the IT Act s.43A and the SPDI Rules apply. The Rules add a detailed breach report within 72 hours, 1-year log retention and a 90-day grievance limit.

**Why is one of your checks failing?**
`dpdp_breach_readiness` fails because the Data Protection Board has not yet published a breach-intimation channel that I could confirm. I chose to show an honest failure tracked by an action (ACT-029) rather than invent a channel.

**What does your Python tool do that a person cannot?**
It checks every link and cross-reference on every change, proves the SoA and risk register agree, reads review frequencies from the policies and compares them with log dates, and uses git to prove the template's licence and Changelog rows were kept. Its first run found two templates that had never been reviewed.

**Why two CI jobs?**
The sample evidence is frozen at 27 November 2026. The blocking job evaluates consistency as of that date, so a passing build stays passing; the weekly informational job uses the real date to show what would become overdue — continuous monitoring.

**How did you use AI, and how did you keep control of it?**
The project's idea is an ISMS that an AI agent can operate. I set the goal and the ground rules (template credit, fictional organisation, labelled evidence, no certification claims, official legal sources) and approved the key decisions the agent proposed — organisation, scope, frameworks, risk appetite. I reviewed the first phases one by one; for the later phases I let the agent work through the approved plan and then reviewed the finished project as a whole. Controls on the AI's work: legal facts labelled with how they were verified, an automated validator, and git history showing every change. Every commit carries a Co-Authored-By line, and NOTICE.md sets out who did what.

**What would you do next in a real company?**
Run the 18 technical checks against real systems in CI with read-only credentials, connect evidence to the tools where it lives (Jira, AWS Config), get legal review of the India overlay, and prepare for a Stage 1 certification audit.

---

## 5. Things not to say

- Don't say the company or its audits are real, or that anything is certified.
- Don't say you wrote the template's original documents — say you adapted them, and point to CONTRIBUTIONS.md.
- Don't say you personally wrote the documents or the Python code — say you directed an AI agent to produce them, reviewed them, and can explain them.
- Don't present legal rows marked "Secondary" or "Not verified" as checked against the official text.

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | 2026-11-27 | Satvik Balla | Pending review by Satvik Balla | Created by the AI agent: honest pitch, 2-minute walkthrough, demo script, likely questions and answers |
| 1.1 | 2026-11-27 | Satvik Balla | Satvik Balla (pre-publication review) | Pitch and answers corrected to describe the roles of Satvik Balla and the AI agent accurately |
