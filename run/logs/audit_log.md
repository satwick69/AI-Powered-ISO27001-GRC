# Audit Log

> **Illustrative sample data — fictional organisation.** Entries are examples for the fictional company
> Vardhaka Pay. Auditors marked *(fictional)* are invented; **no real audit took place** and nothing here
> is an ISO 27001 certification audit.

This log records all ISMS audits and independent reviews. One row per audit. Audit types and required frequencies are defined in [audit_policy.md](../../policies/audit_policy.md).

| Date | Audit type | Scope | Auditor | Findings summary | Report reference |
|------|------------|-------|---------|-----------------|-----------------|
| 2026-02-20 | Technical audit | Penetration test of the web application, public APIs and Android app (staging) | Independent penetration testing firm *(fictional)* | 0 critical, 2 high (fixed within 30 days), 5 medium | Pentest report PT-2026-01 (restricted, TLP:RED) |
| 2026-03-12 | BCP tabletop exercise | Scenario: ransomware on production on a Saturday night, including the CERT-In 6-hour report | CISO with leadership | Recovery steps worked on paper; no pre-filled CERT-In report and no weekend on-call rota | Raised ACT-006 |
| 2026-04-24 | Supplier audit | Partner payment aggregator: security schedule, incident contacts, PCI DSS attestation | COO, CISO | Attestation current; incident notification clause not specific enough | Raised ACT-008 |
| 2026-05-28 | Independent review | Partner bank's annual security assessment of Vardhaka Pay as a technology service provider | Deccan Commercial Bank *(fictional)* | 0 high, 3 medium findings (log retention, DR testing, admin MFA type) | Linked to ACT-007, ACT-009, ACT-005 |
| 2026-06-10 | Filtering rule review | AWS security groups and NACLs, AWS WAF rules, office firewall | Security Engineer; approved by CTO | 4 unused security group rules removed; 1 overly broad staging rule fixed | — |
| 2026-08-18 | Compliance audit | DPDP Act readiness (notices, consent, rights, retention, breach process) and CERT-In Directions | DPO | Retention not automated for closed accounts; DPB breach channel to be confirmed | Raised ACT-019 |
| 2026-10-21 | Internal ISMS audit | Full ISMS against ISO 27001:2022 Clauses 4–10 and a sample of 30 Annex A controls | Kaveri Assurance LLP *(fictional)* | 0 major and 1 minor nonconformity, 3 observations, 4 positive findings | [Internal audit record](../records/internal_audit_2026_10.md) |
| 2026-11-24 | Filtering rule review | AWS security groups and NACLs, AWS WAF rules, office firewall | Security Engineer; approved by CTO | No overly broad rules; WAF rate limit on OTP endpoint lowered | — |

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | ISMS Owner | ISMS Owner | Initial version |
| 1.1 | 2026-11-27 | ISMS Owner | ISMS Owner | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): FY 2026-27 audits, independent review, filtering rule reviews and exercises added (sample data) |
