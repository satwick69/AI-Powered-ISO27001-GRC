# Incident Report — INC-2026-002

> **Illustrative sample data — fictional organisation.** This incident did not happen. It shows how Vardhaka Pay
> (fictional) would complete the [Incident Report Template](../../incidents/incident_report_template.md). The CERT-In
> reference below is invented.

**Incident ID**: INC-2026-002
**Date of Report**: 2026-09-02
**Reported by**: Vikram Nair, CISO
**Contact**: security@vardhakapay.example

---

## 1. Incident Details
**Date/Time noticed** (starts the CERT-In 6-hour clock): 2026-08-29 21:40 IST
**Date/Time of Incident**: 2026-08-29 20:55 IST
**Detection Method**: Automated alert — login from a new device followed by a payout bank account change within one hour
**Severity**: High
**AI Specificity**: None
**Incident commander**: Vikram Nair, CISO

### 1.1 Description
An attacker used a SIM swap to receive a merchant's login OTP, signed in to the merchant's *Vardhaka Pay* account from a new Android device, viewed the merchant's business and customer details, and changed the payout bank account to a mule account. A payout of ₹1.8 lakh was scheduled for the next morning. The fraud rule alerted the security on-call, who froze the merchant's payouts before any money moved.

### 1.2 Impact
- **Confidentiality**: The attacker viewed one merchant's account details and the names and phone numbers of 214 of the merchant's buyers.
- **Integrity**: The payout bank account was changed (reverted within 1 hour).
- **Availability**: The merchant's payouts were paused for 2 days during verification.
- **Regulatory**: Reportable to CERT-In (Annexure I: identity theft, unauthorised access to IT systems/data, attacks affecting digital payment systems). Personal data breach under the DPDP Act affecting the merchant and their buyers. The partner payment aggregator must be informed under the contract.

---

## 2. Notifications

| Recipient | Required? (Yes / No, with reason) | Date/Time sent | Reference | Sent by |
|-----------|-----------------------------------|----------------|-----------|---------|
| CERT-In (within 6 hours of noticing, if an Annexure I type) | Yes — Annexure I types listed above | 2026-08-30 01:50 IST (4 h 10 min after noticing) | CERT-In tracking number *(fictional)* | CISO |
| Data Protection Board — initial intimation | Decision recorded: the DPDP Act's breach intimation duty applies from 13 May 2027; no Board channel confirmed yet. Under current law (IT Act s.43A, SPDI Rules) no Board intimation applies. Practice run: draft prepared and filed internally | — | DPO decision note in Jira SEC-412 | DPO |
| Data Protection Board — detailed report (within 72 hours) | As above | — | — | DPO |
| Affected Data Principals | Yes — merchant informed by phone and email; the merchant chose to inform their buyers, with a template message from Vardhaka Pay (Vardhaka Pay is the Data Processor for buyer data) | 2026-08-30 10:00 IST | — | DPO, Customer Success |
| Affected merchants | Yes (same merchant) | 2026-08-30 10:00 IST | — | Customer Success |
| Payment aggregator / partner bank | Yes — payment aggregator, as required by contract | 2026-08-29 22:30 IST | Aggregator case number *(fictional)* | CISO |
| Police / National Cyber Crime Reporting Portal | Yes — merchant helped to file a complaint at cybercrime.gov.in; Vardhaka Pay supplied logs on request | 2026-08-30 12:30 IST | — | CISO |

---

## 3. Response Actions
### 3.1 Containment
Payouts frozen for the merchant (21:48), attacker sessions revoked and the new device blocked (21:55), payout bank account reverted after verifying the merchant on their registered email and a video call (22:35).

### 3.2 Eradication
The merchant's mobile operator restored the SIM. The account was re-secured with a new device binding and email OTP as a second factor for bank changes.

### 3.3 Recovery
Payouts resumed on 2026-08-31 after the merchant confirmed all invoices and payments. No funds were lost.

### 3.4 Evidence
Application audit logs, device fingerprints and IP addresses for 2026-08-29 exported to the restricted evidence bucket (TLP:RED) by the Security Engineer; hash recorded in SEC-412.

---

## 4. Root Cause Analysis
Merchant login and payout bank changes relied only on SMS OTP, which a SIM swap defeats. There was no cooling period or out-of-band confirmation for bank account changes (risks VP-RISK-001 and VP-RISK-002).

---

## 5. Lessons Learned
- The fraud alert worked and stopped the loss; keep and extend it.
- Bank account changes need a second channel and a cooling period — ACT-002 re-prioritised.
- Device binding and new-device alerts — ACT-001 re-prioritised; new-device login alerts to the merchant's email released (ACT-026).
- The 6-hour CERT-In deadline was met, but the report was written from scratch at midnight — ACT-006.

---

## 6. Approvals
**Incident Response Manager (CISO)**: *signed* Vikram Nair, 2026-09-02
**IT Manager (CTO)**: *signed* Rohan Iyer, 2026-09-02
