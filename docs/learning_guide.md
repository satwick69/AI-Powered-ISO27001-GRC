# Learning Guide

A simple-English guide to the ideas behind this project, with links to where each idea lives in the repository. Read it top to bottom once, then use it as a glossary.

---

## 1. What problem does this solve?

A company holds other people's data and money. Customers, partners and regulators want proof that it is careful. **ISO 27001** is the international standard for being careful in an organised way. To follow it, a company runs an **ISMS** — an Information Security Management System. Despite the name, an ISMS is not software: it is a set of rules, lists, records and habits, plus proof that the habits really happen.

This repository is the ISMS of a pretend Indian fintech, **Vardhaka Pay**, written as plain text so that a person and an AI agent can both read and maintain it.

---

## 2. The words you need

### Governance, risk and compliance (GRC)

| Word | Simple meaning | Where to see it |
|------|----------------|-----------------|
| **GRC** | Governance (who decides), Risk (what could go wrong), Compliance (following the rules and laws) | The whole repository |
| **ISMS** | The organised system of rules, lists, records and reviews for information security | [isms_policy.md](../policies/isms_policy.md) |
| **Scope** | What the ISMS covers and what it does not, with reasons | ISMS Policy, Section 7 |
| **Interested parties** | Everyone who cares about our security: customers, regulators, partners, staff | ISMS Policy, Section 5 |
| **Objective** | A measurable security goal for the year, such as "report 100% of incidents to CERT-In within 6 hours" | ISMS Policy, Section 2 |
| **Policy** | A rule ("all staff use MFA") | [policies/](../policies/) |
| **Procedure** | Step-by-step instructions to follow a rule | [procedures/](../procedures/) |
| **Control** | One specific security practice, such as backups or access reviews | [statement_of_applicability.md](../statement_of_applicability.md) |
| **Annex A** | ISO 27001's list of 93 controls in four groups: organisational (A.5), people (A.6), physical (A.7), technological (A.8) | SoA, Section 4 |
| **Clauses 4–10** | The must-do management steps: context, leadership, planning, support, operation, evaluation, improvement | SoA, Section 3 |

### Risk

| Word | Simple meaning | Where to see it |
|------|----------------|-----------------|
| **Risk** | Something bad that could happen, such as a fraudster taking over a merchant's account | [risks_register.md](../risks/risks_register.md) |
| **Threat / weakness** | Who or what could cause harm / the gap they could use | Risk register columns |
| **Likelihood × impact** | How often it could happen × how bad it would be; together they give the **risk level** | [risk_assessment_procedure.md](../risks/risk_assessment_procedure.md) |
| **Risk appetite** | How much risk the bosses accept. Vardhaka Pay: very low for customer data and payments | [risk_assessment_policy.md](../policies/risk_assessment_policy.md) |
| **Treatment** | What we do about a risk: **Mitigate** (reduce), **Accept**, **Transfer** (e.g. insurance) or **Avoid** (stop the activity) | VP-RISK-018 (Accept), 019 (Transfer), 021 (Avoid) |
| **Residual risk** | The risk left after treatment | Risk register, Residual Risk column |
| **SoA (Statement of Applicability)** | For each of the 93 controls: does it apply, why, is it done, and which document proves it | [statement_of_applicability.md](../statement_of_applicability.md) |

### Evidence and improvement

| Word | Simple meaning | Where to see it |
|------|----------------|-----------------|
| **Register** | A current list (assets, suppliers, AI systems, actions) | [run/registers/](../run/registers/) |
| **Log** | A diary of past events; you only add, never delete | [run/logs/](../run/logs/) |
| **Record** | One filled-in form, such as an incident report | [run/records/](../run/records/) |
| **Evidence** | Proof that the system really runs over time — what auditors ask for | logs and records |
| **Internal audit** | The company checks itself against ISO 27001 (Clause 9.2) | [internal_audit_2026_10.md](../run/records/internal_audit_2026_10.md) |
| **Management review** | Leaders review security once a year and set new objectives (Clause 9.3) | [management_review_2026_05.md](../run/records/management_review_2026_05.md) |
| **Nonconformity** | Something required that is not being done | Internal audit finding IA-2026-01 |
| **Corrective action** | The fix, with an owner and a due date (Clause 10.2) | [actions_register.md](../run/registers/actions_register.md) |
| **Certification** | An accredited external auditor confirms the ISMS meets ISO 27001. **This project is not certified.** | — |

### Security basics used in the documents

| Word | Simple meaning |
|------|----------------|
| **MFA** | Multi-factor authentication: password plus a second proof (phone app, security key) |
| **Phishing-resistant MFA** | MFA that fake websites cannot steal, such as FIDO2 security keys |
| **SSO** | Single sign-on: one company login (Google Workspace) opens all tools, so one switch turns access off |
| **Least privilege** | People get only the access they need |
| **Segregation of duties** | Split risky tasks so one person cannot act alone (the author of code cannot approve it) |
| **Encryption at rest / in transit** | Scrambling stored data / data travelling over the network |
| **RTO / RPO** | Recovery Time Objective (how fast we must be back) / Recovery Point Objective (how much data we may lose) |
| **TLP** | Traffic Light Protocol labels for data sensitivity: CLEAR, GREEN, AMBER, RED |
| **Shared responsibility** | AWS secures the cloud itself; we secure what we put in it |

---

## 3. Indian law in this project

| Law | One-line summary | Where |
|-----|------------------|-------|
| **CERT-In Directions (28 April 2022)** | Report listed cyber incidents to CERT-In **within 6 hours**; keep logs for a rolling **180 days in India**; sync clocks to NIC/NPL; name a Point of Contact | [India overlay](../india/statement_of_applicability_india.md), Section 2 |
| **DPDP Act, 2023** | India's personal data law: notice and consent, reasonable security safeguards, breach notice to the Data Protection Board and affected people, rights to access, correct and erase | India overlay, Section 3 |
| **DPDP Rules, 2025** | Details of the Act; most duties start **13 May 2027**; detailed breach report within 72 hours; keep logs 1 year; answer grievances within 90 days | India overlay, Section 4 |
| **IT Act s.43A + SPDI Rules 2011** | The current personal data rules until the DPDP Act fully starts | India overlay, Section 5 |
| **RBI requirements via contract** | Banks pass RBI's IT outsourcing and data-in-India rules to their technology partners | India overlay, Section 6 |

**Data Fiduciary vs Data Processor**: a Fiduciary decides why data is used (Vardhaka Pay for merchant accounts); a Processor handles data for someone else (Vardhaka Pay for the buyers named on a merchant's invoices). See the [Data Protection Policy](../policies/data_protection_policy.md), Section 3.

---

## 4. AI governance (ISO 42001)

| Word | Simple meaning | Where |
|------|----------------|-------|
| **AIMS** | AI Management System — ISO 42001, the AI version of an ISMS | [aims_policy.md](../iso42001/policies/aims_policy.md) |
| **AI impact assessment** | Before using an AI system: who could be helped or harmed, how badly, and what we do about it | [AIA-2026-002](../run/records/ai_impact_assessment_ai_002_invoice_extractor.md) |
| **Hallucination** | AI confidently gives a wrong answer (INC-2026-003 misread a GSTIN) | [INC-2026-003](../run/records/inc_2026_003_invoice_extraction_errors.md) |
| **Prompt injection** | Hidden instructions in input that try to change the AI's behaviour | VP-RISK-015 |
| **Human oversight** | A person checks the AI's output before it is used | AIA-2026-002, Human Oversight |

---

## 5. Suggested reading order (one session each)

1. [README.md](../README.md), [NOTICE.md](../NOTICE.md) and this guide.
2. [ISMS Policy](../policies/isms_policy.md) — context, scope, objectives.
3. [Risk Assessment Policy](../policies/risk_assessment_policy.md), [procedure](../risks/risk_assessment_procedure.md) and [register](../risks/risks_register.md).
4. [Statement of Applicability](../statement_of_applicability.md) — follow three controls (A.5.18, A.8.13, A.5.24) to their documents and evidence.
5. [Incident Management Policy](../policies/incident_management_policy.md), [Incident Response Plan](../incidents/incident_response_plan.md) and [INC-2026-002](../run/records/inc_2026_002_merchant_account_takeover.md).
6. [India overlay](../india/statement_of_applicability_india.md).
7. [AIMS Policy](../iso42001/policies/aims_policy.md) and the three AI impact assessments.
8. [Architecture](architecture.md) and the code in [scripts/](../scripts/); then run the validator yourself.

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | 2026-11-27 | Satvik Balla | Pending review by Satvik Balla | Created by the AI agent: glossary, Indian law summary, AI governance terms, reading order |
