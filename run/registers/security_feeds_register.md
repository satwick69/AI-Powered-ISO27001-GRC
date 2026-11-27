# Security Feeds Register

> **Fictional organisation.** The feeds are real public sources; the subscription arrangements are examples for
> the fictional company Vardhaka Pay.

This register tracks the security intelligence feeds and communities the organization subscribes to, in support of [A.5.6 — Contact with special interest groups](../../policies/isms_policy.md) and A.5.7 — Threat intelligence. Actions taken based on feed intelligence are recorded in [threat_intel_log.md](../logs/threat_intel_log.md).

All feeds are delivered to the Slack channel `#sec-feeds` and read by the CISO or Security Engineer every working day.

| Feed | Category | URL | Subscription |
|------|----------|-----|--------------|
| CERT-In advisories and vulnerability notes | Government | https://www.cert-in.org.in | Email alerts to security@vardhakapay.example; checked daily |
| CISA KEV (Known Exploited Vulnerabilities) | Government | https://www.cisa.gov/known-exploited-vulnerabilities-catalog | JSON feed pulled daily into `#sec-feeds` |
| RBI notifications | Regulator | https://www.rbi.org.in/Scripts/NotificationUser.aspx | RSS into `#compliance`; DPO reviews weekly |
| MeitY (DPDP Act and Rules updates) | Regulator | https://www.meity.gov.in | Monthly check by the DPO |
| AWS Security Bulletins | Vendor | https://aws.amazon.com/security/security-bulletins/ | RSS into `#sec-feeds` |
| GitHub Advisory Database (Dependabot alerts) | Vendor | https://github.com/advisories | Dependabot alerts on all repositories |
| Google Workspace status and security notices | Vendor | https://www.google.com/appsstatus | Admin console notifications to the IT Administrator |
| OWASP | Community | https://owasp.org | Security Engineer follows project releases (Top 10, ASVS, LLM Top 10) |
| SANS NewsBites | Newsletter | https://www.sans.org/newsletters/newsbites/ | Email subscription for the security team |

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | CISO | ISMS Owner | Initial version |
| 1.1 | 2026-11-27 | CISO | ISMS Owner | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): CERT-In, RBI and MeitY sources added, vendor feeds for AWS, GitHub and Google, subscription details for every feed |
