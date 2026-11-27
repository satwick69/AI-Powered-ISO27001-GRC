# Incident Log

> **Illustrative sample data — fictional organisation.** Incidents are examples for the fictional company Vardhaka Pay; they did not happen.

This log records all security incidents. One row per incident. Use [incident_report_template.md](incident_report_template.md) for detailed per-incident documentation when warranted.

| Incident ID | Date detected | Severity | Summary | Impact | Status | Lessons learned | Closed date |
|-------------|--------------|----------|---------|--------|--------|----------------|-------------|
| INC-2026-001 | 2026-06-30 | Medium | A Customer Success agent entered their Google password on a phishing page; the push MFA request was denied and the account was secured. Reported to CERT-In (phishing attack) 3 h after noticing | Confidentiality: none (sign-in blocked by MFA) | Closed | Push MFA can be phished; security keys for administrators and number matching for all staff (ACT-005); the "Report phishing" button worked | 2026-07-02 |
| [INC-2026-002](../run/records/inc_2026_002_merchant_account_takeover.md) | 2026-08-29 | High | Merchant account takeover through SIM swap; payout bank account changed; payouts frozen before any loss. Reported to CERT-In 4 h 10 min after noticing | Confidentiality: one merchant's details and 214 buyers' contact data viewed. Integrity: payout account changed, reverted within 1 hour | Closed | SMS OTP alone is not enough for payout changes; out-of-band confirmation and cooling period (ACT-002), device binding (ACT-001), new-device alerts (ACT-026) | 2026-09-02 |
| [INC-2026-003](../run/records/inc_2026_003_invoice_extraction_errors.md) | 2026-10-08 | Low | AI invoice extractor misread a GSTIN digit on 12 draft invoices of one merchant (reported in-app, acknowledged in 25 minutes) | Integrity: 12 draft invoices corrected before GST filing | Closed | Confirmation of AI-extracted tax fields made mandatory; GSTIN checksum validation (ACT-014) | 2026-10-09 |

The template's worked example, [INC-EXAMPLE-001](../run/records/examples/inc_example_001_incident_report.md), is kept for reference; it is not a Vardhaka Pay incident.

Severity levels: `Low` | `Medium` | `High` | `Critical` — see [Incident Management Policy](../policies/incident_management_policy.md).

Impact column: brief summary across Confidentiality / Integrity / Availability / Regulatory — see [Incident Management Policy](../policies/incident_management_policy.md).

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | CISO | CEO | Initial version |
| 1.1 | 2026-11-27 | CISO | CEO | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): three FY 2026-27 incidents added (sample data); the template's worked example kept as a reference outside the log |
