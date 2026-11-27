# Incident Report Template

**Incident ID**: [INC-YYYY-NNN]
**Date of Report**: [YYYY-MM-DD]
**Reported by**: [Name, Role]
**Contact**: [Email/Phone]

---

## 1. Incident Details
**Date/Time noticed** (starts the CERT-In 6-hour clock): [YYYY-MM-DD HH:MM IST]
**Date/Time of Incident** (if different): [YYYY-MM-DD HH:MM IST]
**Detection Method**: [e.g., Automated alert, Employee report, Merchant report, Supplier notice]
**Severity**: [Low / Medium / High / Critical — see [Incident Management Policy](../policies/incident_management_policy.md)]
**AI Specificity**: [None / Indirect / Direct]
**Incident commander**: [Name]

### 1.1 Description
[Brief description of the incident, including systems/data affected.]

### 1.2 Impact
Assess each dimension as defined in the [Incident Management Policy](../policies/incident_management_policy.md):
- **Confidentiality**: [e.g., Data exposed (what data, how many people), None]
- **Integrity**: [e.g., Data or payment instructions altered, None]
- **Availability**: [e.g., System downtime and duration, None]
- **Regulatory**: [e.g., CERT-In report required, personal data breach under the DPDP Act, partner notification required, None]

---

## 2. Notifications

| Recipient | Required? (Yes / No, with reason) | Date/Time sent | Reference | Sent by |
|-----------|-----------------------------------|----------------|-----------|---------|
| CERT-In (within 6 hours of noticing, if an Annexure I type) | | | [CERT-In tracking number] | |
| Data Protection Board — initial intimation | | | | |
| Data Protection Board — detailed report (within 72 hours) | | | | |
| Affected Data Principals | | | | |
| Affected merchants | | | | |
| Payment aggregator / partner bank | | | | |
| Police / National Cyber Crime Reporting Portal | | | | |

---

## 3. Response Actions
### 3.1 Containment
[Steps taken to contain the incident (e.g., isolated system, revoked access).]

### 3.2 Eradication
[Steps taken to remove the threat (e.g., malware removal, patch applied).]

### 3.3 Recovery
[Steps taken to restore systems/data (e.g., restored from backup, validated integrity).]

### 3.4 Evidence
[What evidence was preserved, where, and by whom.]

---

## 4. Root Cause Analysis
[Brief analysis of the root cause (e.g., phishing attack, unpatched vulnerability).]

---

## 5. Lessons Learned
[Action items to prevent recurrence (e.g., additional training, new controls), each with an ID in the [Actions Register](../run/registers/actions_register.md).]

---

## 6. Approvals
**Incident Response Manager (CISO)**: _______________________ [Name, Date]
**IT Manager (CTO)**: _______________________ [Name, Date]

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | CISO | ISMS Owner | Initial version |
| 1.1 | 2026-11-27 | CISO | ISMS Owner | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): time noticed (CERT-In clock), incident commander, GDPR example replaced, notifications table (CERT-In, Data Protection Board, Data Principals, merchants, payment partners, police), evidence section, lessons learned linked to the actions register |
