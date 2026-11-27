# Annual ISMS Management Review — May 2026

> **Illustrative sample data — fictional organisation.** This record shows how Vardhaka Pay (fictional) would
> complete the [Management Review Template](../../procedures/management_review_template.md). No real meeting took place.

**Date:** 2026-05-20
**Location / Format:** Bengaluru office board room and video call
**Facilitator:** Meera Kulkarni — ISMS Owner (COO)
**Minutes recorded by:** Arun Thomas, Security Engineer

---

## 1. Stakeholders

| Name | Role | Present |
|------|------|---------|
| Kavya Raman | CEO | ☑ |
| Meera Kulkarni | ISMS Owner (COO) | ☑ |
| Vikram Nair | CISO | ☑ |
| Rohan Iyer | CTO | ☑ |
| Neha Joshi | CPO | ☑ |
| Farah Siddiqui | DPO | ☑ |
| Sanjana Reddy | Head of Data & AI | ☑ |

**Apologies:** None.

---

## 2. Review of Actions Decided at the Previous Meeting

This is the first formal management review of the ISMS; the previous meeting was the ISMS kick-off (November 2025).

| # | Action | Owner | Due Date | Status | Comments |
|---|--------|-------|----------|--------|----------|
| 1 | Adopt an ISMS based on ISO 27001:2022 and write the core policies | ISMS Owner | 2026-03-31 | ☑ Completed | Policies approved in March 2026 |
| 2 | Start a DPDP readiness programme after the DPDP Rules were notified | DPO | 2026-04-30 | ☑ Completed | Programme running; compliance audit planned for August |
| 3 | Run a first incident response tabletop exercise | CISO | 2026-03-31 | ☑ Completed | Held 2026-03-12; gaps raised as ACT-006 |

**Summary:** All kick-off actions completed.

---

## 3. Reminder of Previous Period Security Objectives

| # | Objective (FY 2025-26) | Owner | Target Date |
|---|-----------|-------|-------------|
| 1 | Write and approve core ISMS policies | ISMS Owner | 2026-03-31 |
| 2 | MFA on all staff accounts | CTO | 2026-03-31 |
| 3 | Security awareness training for all staff | CPO | 2026-03-31 |

---

## 4. Fulfilment of Security Objectives

| # | Objective | Status | Evidence | Comments |
|---|-----------|--------|----------|----------|
| 1 | Core ISMS policies | ☑ Achieved | Git history of `policies/` | — |
| 2 | MFA on all staff accounts | ☑ Achieved | Google Workspace and AWS reports | Administrators still use push MFA (VP-RISK-005) |
| 3 | Training for all staff | ☐ Partially | [Training Log](../logs/training_log.md) | 93% by 31 March; 100% after the April refresher |

**Overall assessment:** Foundations are in place; the focus for FY 2026-27 is operating the ISMS and producing evidence.

---

## 5. New Security Objectives for the Upcoming Period

The ten objectives O1–O10 for FY 2026-27 were approved as written in Section 2 of the [ISMS Policy](../../policies/isms_policy.md), with targets, measures and owners.

---

## 6. Review of Internal and External Issues

### 6.1 Internal Issues
Headcount grew from 72 to 85 employees (plus about 15 contractors and interns); a Head of Data & AI was hired; *Vardhaka Insights* moved from beta to general availability.

### 6.2 External Issues
The DPDP Rules, 2025 (notified November 2025) apply most obligations from 13 May 2027. CERT-In advisories show more SIM-swap and KYC-themed phishing against merchants.

### 6.3 Changes to Interested Parties
The partner bank announced its annual security assessment for 28 May 2026.

---

## 7. Security Performance

| Metric | Target | Actual | Trend | Comments |
|--------|--------|--------|-------|----------|
| Number of security incidents | — | 2 (both Low) | → | — |
| Patch compliance (critical, internet-facing, 7 days) | ≥ 95% | 88% | ↑ | Dependabot auto-merge for patch releases agreed |
| Security awareness training completion rate | 100% | 100% | ↑ | After the April refresher |
| Access rights reviews completed on time | 100% | 100% | → | — |
| Backup and recovery tests passed | 100% | 100% | → | One database test in FY 2025-26 |

**Overall performance assessment:** Acceptable for the first year; patch compliance needs attention.

---

## 8. Discussion and Analysis of Non-Conformities

No nonconformities were raised in FY 2025-26 because no internal audit had yet taken place. Decision: commission an independent internal audit in FY 2026-27 (ACT-025).

---

## 9. Performance Evaluation of Security Controls

| Control Area | Assessment | Evidence | Action Required |
|--------------|------------|----------|-----------------|
| Access control | ☑ Partially | Push MFA for administrators | Security keys (ACT-005) |
| Incident management | ☑ Partially | Tabletop exercise | Pre-filled reports, on-call rota (ACT-006) |
| Backup and recovery | ☑ Effective | Restore test log | — |
| Cloud security | ☑ Partially | Security Hub score 81% | Continuous configuration checks (ACT-003) |

---

## 10. Feedback from Interested Parties

| Interested Party | Feedback / Requirement | Impact on ISMS | Action Required |
|-----------------|----------------------|----------------|-----------------|
| Partner bank | Expects evidence of log retention and DR testing | Contractual | ACT-007, ACT-009 |
| Merchants | Asked whether invoice photos are used to train AI | Responsible AI | ACT-013 |

---

## 11. Risk Evaluation

- **Total risks identified:** 21 (FY 2026-27 risk assessment, approved in this meeting)
- **Risks treated / mitigated:** 18
- **Risks accepted:** 1 (VP-RISK-018)
- **Risks transferred / avoided:** 1 / 1

Reference: **[Risk Register](../../risks/risks_register.md)**

---

## 12. Risk Discussion

| Risk | Current Treatment | Decision | Owner |
|------|------------------|----------|-------|
| VP-RISK-001 Merchant account takeover | Planned | ☑ Treat — top priority | CTO |
| VP-RISK-019 Cost of a major incident | None | ☑ Transfer — get cyber insurance quotes | COO |

Risk appetite in the [Risk Assessment Policy](../../policies/risk_assessment_policy.md) confirmed without change.

---

## 13. Opportunities for Continual Improvement

| # | Opportunity | Potential Benefit | Priority | Owner |
|---|-------------|------------------|----------|-------|
| 1 | Automate ISMS consistency checks in CI | Fewer manual errors; always-ready audit evidence | Medium | CISO |

---

## 14. Minutes and Action Plan

| # | Action | Owner | Due Date | Priority |
|---|--------|-------|----------|----------|
| 1 | Commission an independent internal ISMS audit (ACT-025) | ISMS Owner | 2026-10-31 | High |
| 2 | Approve budget for security keys and cyber insurance (ACT-005, ACT-018) | CEO | 2026-06-30 | High |

**Next management review scheduled:** May 2027

---

## 15. Decisions and Validation

| Decision | Approved By | Date |
|----------|-------------|------|
| Security objectives for upcoming period approved | CEO | 2026-05-20 |
| Risk treatment decisions approved | CEO | 2026-05-20 |
| ISMS Policy and scope confirmed / updated | CEO | 2026-05-20 |
| Resource allocation confirmed | CEO | 2026-05-20 |

**Meeting closed at:** 17:30 IST

**Minutes approved by:** Meera Kulkarni — ISMS Owner **Date:** 2026-05-22
