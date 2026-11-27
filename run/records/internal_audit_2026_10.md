# Internal ISMS Audit Report — October 2026

> **Illustrative sample data — fictional organisation.** Vardhaka Pay and the audit firm Kaveri Assurance LLP
> are fictional. **No real audit took place.** This is an internal audit (ISO 27001 Clause 9.2), not a
> certification audit, and it does not mean that Vardhaka Pay is certified.

| Field | Details |
|-------|---------|
| Audit dates | 2026-10-19 to 2026-10-21 |
| Audit type | Internal ISMS audit (see the [Audit Policy](../../policies/audit_policy.md)) |
| Auditor | Kaveri Assurance LLP *(fictional)* — independent of the areas audited |
| Scope | ISO 27001:2022 Clauses 4–10; a sample of 30 Annex A controls covering access control, supplier security, incident management, backup, logging and secure development |
| Criteria | ISO 27001:2022; Vardhaka Pay ISMS documents; CERT-In Directions; partner bank contract security schedule |
| Method | Document review (this repository and its git history), interviews with 9 people, sampling of logs and tickets, observation of an access review |

---

## 1. Summary

| Classification | Count |
|----------------|-------|
| Non-conformity (Major) | 0 |
| Non-conformity (Minor) | 1 |
| Observation | 3 |
| Positive finding | 4 |

The ISMS is designed well and is operating. Objectives are measurable and tracked, and risk treatment is linked to actions. The main weakness is that some controls rely on manual steps that are easy to miss.

---

## 2. Findings

| ID | Classification | Clause / control | Finding | Evidence | Action |
|----|----------------|------------------|---------|----------|--------|
| IA-2026-01 | Non-conformity (Minor) | A.5.18, A.8.2 | The Q1 FY 2026-27 access review (July 2026) did not cover Bitwarden shared vaults, which hold break-glass credentials. Corrected in the October review, but the review scope is not written down. | [Access Review Log](../logs/access_review_log.md) | ACT-024 |
| IA-2026-02 | Observation | A.5.24 | CERT-In and Data Protection Board report drafts are still being prepared; the 6-hour target was met in INC-2026-002 thanks to individual effort, not a prepared process. | [INC-2026-002](inc_2026_002_merchant_account_takeover.md) | ACT-006 |
| IA-2026-03 | Observation | Clause 9.1 | ISMS consistency checks (links, SoA–risk alignment, evidence dates) are done by hand before reviews. | Interviews | ACT-027 |
| IA-2026-04 | Observation | A.5.34 | Retention of closed merchant accounts is not yet automated. | Compliance audit 2026-08-18 | ACT-019 |
| IA-2026-05 | Positive finding | Clause 6.1, 8.3 | Every Mitigate risk cites controls that resolve to the SoA and has a tracked action. | [Risk Register](../../risks/risks_register.md) | — |
| IA-2026-06 | Positive finding | A.8.13 | The June restore test exceeded the RTO; the cause was fixed and re-tested in September. | [Backup Restore Test Log](../logs/backup_restore_test_log.md) | — |
| IA-2026-07 | Positive finding | A.8.32 | Branch protection and pull request reviews were enforced on all 12 sampled production changes. | GitHub | — |
| IA-2026-08 | Positive finding | A.6.3 | Phishing simulation click rate fell from 6.9% to 4.1%. | [Training Log](../logs/training_log.md) | — |

---

## 3. Recommendations
1. Write the access review scope (systems list) into the Access Control Policy or a review checklist.
2. Finish the CERT-In and Data Protection Board report drafts and test them in the next exercise.
3. Automate the repository consistency checks so they run on every change.

---

## 4. Distribution and Follow-up
Report sent to the ISMS Owner, CISO and CTO on 2026-10-23. Actions are tracked in the [Actions Register](../registers/actions_register.md). A summary will be presented at the next management review (May 2027). The minor non-conformity must be closed within 90 days (by 2027-01-19).

**Lead auditor:** Kaveri Assurance LLP *(fictional)* — 2026-10-23
**Acknowledged by:** Meera Kulkarni, ISMS Owner — 2026-10-24
