# Incident Report — INC-2026-003

> **Illustrative sample data — fictional organisation.** This incident did not happen. It is an example of an
> AI-related incident for the fictional company Vardhaka Pay.

**Incident ID**: INC-2026-003
**Date of Report**: 2026-10-09
**Reported by**: Sanjana Reddy, Head of Data & AI
**Contact**: ai-feedback@vardhakapay.example

---

## 1. Incident Details
**Date/Time noticed**: 2026-10-08 11:05 IST (merchant report received through the in-app "Report a problem with AI suggestions" link)
**Date/Time of Incident**: 2026-10-06 to 2026-10-08
**Detection Method**: External report from a merchant (acknowledged at 11:30 IST, 25 minutes after receipt)
**Severity**: Low
**AI Specificity**: Direct
**Incident commander**: Sanjana Reddy, Head of Data & AI

### 1.1 Description
The Invoice Data Extractor (AI-002) misread one digit of the supplier GSTIN on 12 invoices uploaded as low-resolution phone photos by one merchant. The merchant had turned off the optional review step and saved the suggestions directly.

### 1.2 Impact
- **Confidentiality**: None.
- **Integrity**: 12 draft invoices held a wrong GSTIN. The merchant noticed before filing their GST return.
- **Availability**: None.
- **Regulatory**: None. Not a CERT-In Annexure I type (no attack or malicious activity). No personal data breach.

---

## 2. Notifications

| Recipient | Required? (Yes / No, with reason) | Date/Time sent | Reference | Sent by |
|-----------|-----------------------------------|----------------|-----------|---------|
| CERT-In | No — not a cyber security incident | — | — | — |
| Data Protection Board / Data Principals | No — no personal data breach | — | — | — |
| Affected merchants | Yes — the reporting merchant; list of affected invoices provided | 2026-10-08 14:00 IST | — | Customer Success |
| Payment aggregator / partner bank | No — payments not affected | — | — | — |
| Police | No | — | — | — |

---

## 3. Response Actions
### 3.1 Containment
The option to turn off the review step was disabled for all merchants (feature flag) on 2026-10-08 13:10 IST.

### 3.2 Eradication
Added a GSTIN checksum validation to the extractor's output schema, so an invalid GSTIN is never pre-filled.

### 3.3 Recovery
The merchant corrected the 12 invoices with help from Customer Success.

### 3.4 Evidence
Prompts, model outputs and confidence scores for the 12 uploads kept for 30 days for analysis, then deleted according to the retention schedule.

---

## 4. Root Cause Analysis
Low-quality images, no confidence threshold, no validation of GSTIN check digits, and a setting that let users skip confirmation (VP-RISK-014).

---

## 5. Lessons Learned
- Human confirmation must not be optional for AI-extracted tax fields — part of ACT-014.
- Validate AI output with deterministic rules (checksums) wherever they exist.
- The external AI reporting route worked and was acknowledged within the 1-hour interval.

---

## 6. Approvals
**Incident Response Manager (CISO)**: *signed* Vikram Nair, 2026-10-09
**IT Manager (CTO)**: *signed* Rohan Iyer, 2026-10-09
