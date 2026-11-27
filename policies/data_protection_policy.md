# Data Protection Policy

## 1. Purpose
This policy ensures the protection of personal data processed by Vardhaka Pay, in compliance with ISO 27001:2022 (Control A.5.34 — Privacy and protection of PII) and India's **Digital Personal Data Protection Act, 2023** (the "DPDP Act") and **Digital Personal Data Protection Rules, 2025** (the "DPDP Rules"). The detailed legal mapping, with sources, is kept in the [India regulatory overlay](../india/statement_of_applicability_india.md).

**Transition.** The DPDP Rules were notified on 13 November 2025. Most obligations of Data Fiduciaries apply from **13 May 2027**. Until then, the Information Technology Act, 2000 (section 43A) and the IT (Reasonable Security Practices and Procedures and Sensitive Personal Data or Information) Rules, 2011 continue to apply; payout bank account details are "sensitive personal data" under those Rules. Vardhaka Pay applies the DPDP requirements now so that it is ready before they become mandatory.

## 2. Scope
This policy applies to all employees, contractors, and third parties who process personal data on behalf of the Company, in any system in the scope of the [ISMS Policy](isms_policy.md).

## 3. Our Role Under the DPDP Act

| Personal data | Whose data | Vardhaka Pay's role | Why |
|---------------|------------|---------------------|-----|
| Merchant account and contact details, payout bank accounts | Merchant owners and staff | **Data Fiduciary** | Vardhaka Pay decides why and how this data is processed |
| Employee and candidate data | Staff and job applicants | **Data Fiduciary** | Vardhaka Pay is the employer |
| Buyer and payer details on merchants' invoices | Merchants' customers | **Data Processor** for the merchant | The merchant decides to invoice their customer; Vardhaka Pay processes the data on the merchant's instructions under its terms of service |
| Website visitors and marketing leads | Prospects | **Data Fiduciary** | Vardhaka Pay runs its own marketing |

Where Vardhaka Pay is a Data Processor, it processes personal data only on the merchant's instructions and supports merchants in meeting their own duties.

## 4. Policy Statements
### 4.1 Data Classification
Data classification levels and handling requirements are defined in the [Data Classification Policy](data_classification_policy.md). All personal data is at least **TLP:AMBER**; payout bank account details are **TLP:RED**.

### 4.2 Lawful Processing, Notice and Consent
- Personal data is processed only for a lawful purpose, either with the Data Principal's **consent** or for a **legitimate use** permitted by the DPDP Act (for example, employment purposes).
- When consent is the basis, a clear **notice** in English (and, on request, in other languages listed in the Eighth Schedule to the Constitution) tells the person what data is collected, why, how to withdraw consent and how to complain.
- Withdrawing consent is as easy as giving it. Marketing messages need separate consent (see the [Roles and Responsibilities Policy](roles_and_responsibilities_policy.md), CMO).

### 4.3 Data Minimisation and Purpose Limitation
- Collect only the data needed for the stated purpose. For example, the invoice extraction model receives the invoice image but bank account numbers are redacted first (VP-RISK-013).
- Do not reuse personal data for a new purpose without a new lawful basis.

### 4.4 Reasonable Security Safeguards
The Company protects personal data with reasonable security safeguards, including:
- **Storage**: encryption at rest (AWS KMS), field-level encryption for bank account details, and access controls (see the [Cryptography Policy](cryptography_policy.md) and [Access Control Policy](access_control_policy.md)).
- **Transmission**: encryption in transit (TLS 1.2 or higher).
- **Monitoring**: access logs that record who accessed personal data, kept for at least one year (DPDP Rules, Rule 8(3)).
- **Continuity**: backups so personal data stays available and accurate (see the [Backup Procedure](../procedures/backup_procedure.md)).
- **Processors**: contracts with every Data Processor that require equivalent safeguards (see the [Supplier Security Policy](supplier_security_policy.md)).

### 4.5 Storage Limitation and Erasure
- Personal data is kept only as long as needed for its purpose or as required by law, as set out in the [Data Retention and Disposal Policy](data_retention_disposal_policy.md), and then erased.

### 4.6 Rights of Data Principals
The Company supports these rights of Data Principals under the DPDP Act:
- Right to **access** a summary of their personal data and how it is processed.
- Right to **correction, completion, updating and erasure** of their personal data.
- Right to **grievance redressal**.
- Right to **nominate** another person to exercise their rights in case of death or incapacity.

Requests are received at `dpo@vardhakapay.example` or in the app, logged in Jira, and answered within **30 days** (an internal target, well within the DPDP Rules' maximum of 90 days for resolving grievances). The business contact details of the person who answers Data Principals' questions (the DPO) are published in the app and on the website, as required by section 8(9) of the DPDP Act.

### 4.7 Children's Data
Vardhaka Pay's products are for businesses and are not directed at children. If the Company learns it holds a child's personal data without verifiable parental consent, the data is deleted.

### 4.8 Data Location and Transfers
- Customer personal data and payment data are stored in **India** (AWS Mumbai and Hyderabad).
- Personal data is not transferred to any country that the Government of India has restricted under the DPDP Act. Any new transfer outside India needs DPO approval.

### 4.9 Personal Data Breach Notification
- Suspected personal data breaches shall be reported to the CISO **within 1 hour** of discovery (Slack `#security` or the security on-call).
- The DPO, with the CISO, notifies the **Data Protection Board of India** and **each affected Data Principal** as the DPDP Rules require — an initial intimation without delay and a detailed report within 72 hours of becoming aware of the breach.
- Where Vardhaka Pay is a Data Processor, it informs the affected merchants without delay so they can meet their own obligations.
- If the breach is also a reportable cyber incident, CERT-In is notified within 6 hours (see the [Incident Management Policy](incident_management_policy.md)).

## 5. Roles and Responsibilities
### 5.1 DPO (Owner)
- Oversees compliance with the DPDP Act and Rules and maintains this policy.
- Acts as the published contact for Data Principals' questions and grievances and for the Data Protection Board.

### 5.2 CTO and IT Administrator
- Implement technical controls for data protection.

### 5.3 Employees
- Comply with data handling procedures and report breaches immediately.

## 6. Compliance
Non-compliance with this policy may result in disciplinary action, up to and including termination of employment or contracts, and legal penalties. Under the Schedule to the DPDP Act, the Data Protection Board can impose penalties of up to ₹250 crore for failing to take reasonable security safeguards and up to ₹200 crore for failing to notify a personal data breach.

## 7. Review and Updates
This policy will be reviewed every 12 months or after changes to data protection law, including as the DPDP Rules come into force in phases.


---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | DPO | ISMS Owner | Initial version |
| 1.1 | 2026-11-27 | DPO | ISMS Owner | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): GDPR replaced by the DPDP Act 2023 and DPDP Rules 2025; Data Fiduciary and Data Processor roles; consent, notice, minimisation, reasonable security safeguards, storage limitation, Data Principal rights, children's data, data location, breach notification to the Data Protection Board and CERT-In |
| 1.2 | 2026-11-27 | DPO | ISMS Owner | Link to the India regulatory overlay added |
