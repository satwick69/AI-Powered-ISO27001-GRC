# Supplier Register

> **Illustrative sample data — fictional organisation.** Supplier relationships, review dates and notes are
> examples for the fictional company Vardhaka Pay. Names marked *(fictional)* are invented companies.
> Certifications of real suppliers are as publicly stated by those suppliers and must be re-checked at each review.

Current state of third-party suppliers. One row per supplier. Update rows in place when status changes. Reviews follow the [Supplier Security Policy](../../policies/supplier_security_policy.md) using the [Supplier Security Review Template](../../procedures/supplier_security_review_template.md).

| Supplier ID | Supplier | Department | Description | Certifications | Last reviewed | Next review | Status | Notes |
|-------------|----------|------------|-------------|---------------|---------------|-------------|--------|-------|
| SUP-001 | Amazon Web Services | Engineering | Cloud hosting (Mumbai production, Hyderabad DR) and the managed LLM service (Amazon Bedrock) used by AI-002 | ISO 27001, SOC 2 Type 2, PCI DSS | 2026-06-15 | 2027-06-15 | Active | Critical. AI usage: yes (Bedrock). No-training and no-retention terms being confirmed (ACT-013) |
| SUP-002 | Sahyog Payments Pvt Ltd *(fictional)* | Finance | RBI-authorised payment aggregator: payment links, UPI, hosted card checkout | ISO 27001, PCI DSS | 2026-04-20 | 2027-04-20 | Active | Critical. Holds all card data. Contract update in progress (ACT-008) |
| SUP-003 | Deccan Commercial Bank *(fictional)* | Finance | Partner bank for settlement accounts | — (RBI-regulated bank) | 2026-05-10 | 2027-05-10 | Active | Performs an annual security assessment of Vardhaka Pay |
| SUP-004 | Google Workspace | IT | Email, identity provider (SSO), documents | ISO 27001, SOC 2 Type 2 | 2026-07-01 | 2027-07-01 | Active | AI usage: Gemini features turned off for Company data until reviewed |
| SUP-005 | GitHub | Engineering | Source code hosting, CI/CD (GitHub Actions), Copilot | ISO 27001, SOC 2 Type 2 | 2026-07-01 | 2027-07-01 | Active | AI usage: yes (Copilot Business, AI-003); business terms exclude training on Company code |
| SUP-006 | Slack | IT | Internal messaging and incident channels | ISO 27001, SOC 2 Type 2 | 2026-07-01 | 2027-07-01 | Active | — |
| SUP-007 | Atlassian (Jira) | Engineering | Issue tracking | ISO 27001, SOC 2 Type 2 | 2026-07-01 | 2027-07-01 | Active | — |
| SUP-008 | Jamf | IT | Mobile device management for MacBooks | ISO 27001, SOC 2 Type 2 | 2026-08-01 | 2027-08-01 | Active | — |
| SUP-009 | Bitwarden (Managed Service) | IT | Password management | ISO 27001, SOC 2 Type 2 | 2026-08-01 | 2027-08-01 | Active | Approved supplier listed in the Supplier Security Policy |
| SUP-010 | TeleBridge SMS *(fictional)* | Engineering | SMS one-time passwords and payment notifications | ISO 27001 | 2026-03-01 | 2027-03-01 | Active | Sees phone numbers and message text only |
| SUP-011 | Ledgerline GSP *(fictional)* | Engineering | GST Suvidha Provider for e-invoice generation | ISO 27001 | 2026-08-12 | 2027-08-12 | Active | Receives invoice data needed for the e-invoice |
| SUP-012 | Kaveri Assurance LLP *(fictional)* | ISMS | Independent internal auditor | — | 2026-09-01 | 2027-09-01 | Active | Read-only access during audits; NDA signed |
| SUP-013 | Verifya Background Checks *(fictional)* | People | Pre-employment background verification | ISO 27001 | 2026-02-10 | 2027-02-10 | Active | Receives candidate personal data with consent |

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | COO | CEO | Initial version |
| 1.1 | 2026-11-27 | COO | CEO | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): 13 suppliers with review dates, criticality and AI usage notes (sample data) |
