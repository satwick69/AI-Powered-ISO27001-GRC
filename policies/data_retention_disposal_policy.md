# Data Retention and Disposal Policy

## 1. Purpose
This policy outlines the requirements for retaining and disposing of data in compliance with **ISO 27001:2022 (Controls A.5.33 — Protection of records, and A.8.10 — Information deletion)** and Indian legal and contractual obligations. It ensures that data is kept only as long as necessary — a core principle of the DPDP Act — and disposed of securely.

## 2. Scope
This policy applies to all employees, contractors, and third parties who handle data on behalf of Vardhaka Pay. It covers all data, including:
- Customer data (merchant, buyer and payment data)
- Employee and candidate data
- Intellectual property
- Financial records
- Operational data (logs, backups, AI processing data)

## 3. Data Retention
### 3.1 Retention Periods
Data shall be retained for the minimum period required by law, contract or business need. The following retention schedule applies. Where Vardhaka Pay acts as a Data Processor for a merchant, the merchant's instructions apply within these limits.

| **Data Type** | **Retention Period** | **Basis** |
|---------------|----------------------|-----------|
| Merchant account and contact data | While the account is active, then **180 days** after closure (time for the merchant to export data), then erased | Business need; DPDP Act storage limitation |
| Merchant KYC details (PAN, GSTIN, business documents) | **5 years** after account closure | Contract with the partner payment aggregator |
| Payout bank account details | While the account is active; erased **180 days** after closure | Business need |
| Invoices and buyer details created by merchants | While the merchant's account is active, then **180 days** after closure | Merchant's instruction (Vardhaka Pay is a Data Processor) |
| Payment status and reconciliation records | **5 years** after the transaction | Contract with the partner payment aggregator |
| Uploaded invoice files (PDF and photos) | **180 days** after upload; the confirmed invoice fields are kept with the account | Data minimisation |
| AI invoice-extraction request content (prompts and model responses) | **30 days** | Data minimisation; debugging |
| AI processing logs (metadata: who, when, which document) | **1 year** | DPDP Rules, Rule 8(3) |
| Application, security and cloud logs | **1 year** | CERT-In Directions (minimum 180 days in India); DPDP Rules, Rule 8(3) |
| Database backups | **35 days** (daily), rolling | Recovery need (see the [Backup Procedure](../procedures/backup_procedure.md)) |
| Company financial and tax records | **8 years** from the end of the financial year | Companies Act, 2013, section 128(5) |
| Employee records (including payroll) | **8 years** after leaving | Payroll records are financial records |
| Records of unsuccessful job candidates | **1 year** after the decision | Business need |
| Marketing leads | **2 years** after last contact, or until consent is withdrawn | DPDP Act consent |
| Office CCTV footage | **30 days** | Physical security |
| ISMS records (audits, reviews, risk assessments) | At least **3 years** (one certification cycle); kept in git history | ISO 27001 evidence |
| Intellectual property (source code, models) | As long as in use | Business need |

The DPO reviews this schedule every 12 months and whenever a law changes. Data under a **legal hold** (for example, during an investigation or dispute) is not deleted until the DPO lifts the hold.

### 3.2 Storage Requirements
- Data shall be stored securely, with access restricted to authorized personnel.
- Encryption shall be used for sensitive data at rest and in transit, as defined in the [Cryptography Policy](cryptography_policy.md).
- Backups shall be tested quarterly to ensure data integrity.
- Retention is applied automatically where possible: S3 lifecycle rules, CloudWatch log group retention, AWS Backup lifecycle and a scheduled job that erases data of closed accounts (ACT-019).

## 4. Data Disposal
### 4.1 Disposal Methods
Data shall be disposed of securely to prevent unauthorized access. Approved disposal methods include:

| **Data Type** | **Disposal Method** | **Notes** |
|---------------|---------------------|-----------|
| Data in AWS | Deletion through the application or lifecycle rules; encrypted backups expire automatically | Deleting the KMS key makes any remaining copies unreadable (cryptographic erasure) |
| Data on laptops | MDM remote wipe and FileVault cryptographic erasure | See the [Disposal and Destruction Policy](disposal_destruction_policy.md) |
| Physical records | Cross-cut shredding | Very little paper is used |
| Hardware | Wipe, then a certified e-waste recycler | Certificate of destruction required |

### 4.2 Disposal Process
- Disposal of devices and physical media is recorded in the [Asset Disposal Log](../run/logs/asset_disposal_log.md).
- A designated employee (the IT Administrator) verifies the disposal.
- Third-party suppliers shall provide a certificate of destruction.
- Automated deletion jobs write a record of what was deleted (counts and categories, not the personal data itself) to the application logs.

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | DPO | ISMS Owner | Initial version |
| 1.1 | 2026-11-27 | DPO | ISMS Owner | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): retention schedule with Indian legal and contractual basis (Companies Act s.128(5), CERT-In, DPDP Rules 8(3), partner contract), DPDP storage limitation, AI data retention, legal holds, automated retention in AWS, cryptographic erasure |
