# Threat Intelligence Log

> **Illustrative sample data — fictional organisation.** Entries are realistic examples for the fictional
> company Vardhaka Pay. Except where a real public event is named with its date, the advisories described are
> generic examples, not quotations of real advisories.

This log records actions taken based on intelligence from feeds listed in [security_feeds_register.md](../registers/security_feeds_register.md). One row per action. Supported by [A.5.6 — Contact with special interest groups](../../policies/isms_policy.md) and A.5.7 — Threat intelligence.

| Date | Feed | Intelligence summary | Action taken | Owner |
|------|------|---------------------|--------------|-------|
| 2025-11-14 | MeitY (DPDP Act and Rules updates) | Real event: the Digital Personal Data Protection Rules, 2025 were notified on 13 November 2025, with most obligations applying after 18 months (13 May 2027) | DPO started a DPDP readiness programme; compliance audit scheduled for August 2026 | DPO |
| 2026-03-04 | CERT-In advisories and vulnerability notes | Example: advisory on phishing campaigns impersonating payment apps and asking small merchants to "re-verify KYC" | Warning sent to all merchants in-app; Customer Success briefed; phishing simulation theme for Q1 | CISO |
| 2026-06-02 | CISA KEV | Example: actively exploited vulnerability in a widely used reverse-proxy component | Confirmed not used in Vardhaka Pay images (Trivy SBOM search); no exposure | Security Engineer |
| 2026-08-11 | GitHub Advisory Database (Dependabot alerts) | Example: critical vulnerability in a PDF parsing library used by the invoice upload service | Patched and deployed in 3 days (critical, internet-facing: 7-day deadline met) | CTO |
| 2026-10-06 | AWS Security Bulletins | Example: bulletin about a misconfiguration pattern exposing container environment variables | Checked all ECS task definitions; secrets already come from Secrets Manager; no action needed | Security Engineer |
| 2026-11-03 | CERT-In advisories and vulnerability notes | Example: advisory on SIM-swap fraud used to take over accounts protected only by SMS OTP | Linked to VP-RISK-001; device binding (ACT-001) prioritised; new-device login alerts released (ACT-026) | CISO |

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | CISO | ISMS Owner | Initial version |
| 1.1 | 2026-11-27 | CISO | ISMS Owner | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): threat intelligence entries with actions, linked to risks and actions (sample data) |
