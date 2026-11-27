# Compliance Policy

## 1. Purpose
This policy ensures Vardhaka Pay's compliance with legal, regulatory, and contractual obligations related to information security in alignment with **ISO 27001:2022 (Controls A.5.31 – A.5.36)**, which cover legal and regulatory requirements, intellectual property rights, protection of records, privacy, independent review, and compliance with policies.

## 2. Scope
This policy applies to all employees, contractors, and third parties with access to the Company's information systems or data.

## 3. Policy Statements
### 3.1 Legal and Regulatory Compliance
- The Company shall comply with all applicable laws and regulations. The main ones for information security are:

| Law / regulation | Why it applies |
|------------------|----------------|
| Information Technology Act, 2000 (including sections 43A, 70B and 72A) | General Indian IT law; section 70B is the basis of CERT-In's powers |
| IT (Reasonable Security Practices and Procedures and Sensitive Personal Data or Information) Rules, 2011 | Apply to personal data until the DPDP Act's main obligations start on 13 May 2027 |
| CERT-In Directions of 28 April 2022 | Incident reporting within 6 hours, 180-day logs in India, clock synchronisation, CERT-In point of contact |
| Digital Personal Data Protection Act, 2023 and DPDP Rules, 2025 | Processing of personal data of merchants, their buyers, staff and prospects |
| Companies Act, 2013 | Retention of books of account and financial records |
| Telecom Commercial Communications Customer Preference Regulations, 2018 (TRAI) | Rules for commercial SMS sent to merchants |
| RBI requirements passed down by contract (IT outsourcing directions, storage of payment data in India) | Vardhaka Pay is a technology service provider to RBI-regulated partners |

- The DPO keeps the detailed legal mapping, with sources, in the [India regulatory overlay](../india/statement_of_applicability_india.md), and watches for changes through the regulator feeds in the [Security Feeds Register](../run/registers/security_feeds_register.md).
- Legal advice shall be sought for new or updated regulations.

### 3.2 Contractual Obligations
- The Company shall comply with all contractual obligations related to information security, in particular the security schedules of the partner payment aggregator and partner bank and the data processing terms agreed with merchants.
- Third parties shall be held accountable for their compliance with contractual security requirements.

### 3.3 Intellectual Property Rights
- The Company shall respect intellectual property rights (e.g., software licences, open-source licences, copyrights).
- Open-source licences are checked automatically in CI (see the [Secure Development Policy](secure_development_policy.md)); SaaS licences are tracked by the IT Administrator.
- Unauthorized use or distribution of copyrighted material is prohibited.

### 3.4 Records Management
- Records shall be retained and disposed of in accordance with legal and regulatory requirements, as set out in the [Data Retention and Disposal Policy](data_retention_disposal_policy.md).
- Records shall be protected from unauthorized access or modification. ISMS records are kept in git, which provides version history and an audit trail.

### 3.5 Privacy
- Personal data is protected as defined in the [Data Protection Policy](data_protection_policy.md).

### 3.6 Audits and Assessments
- Internal audits and an independent review shall be conducted annually to verify compliance, as defined in the [Audit Policy](audit_policy.md).
- Compliance with security policies is also checked continuously: [scripts/validate.py](../scripts/validate.py) runs automated consistency and evidence checks in GitHub Actions on every change, and the agent-run checks in the `checks/` directory are run by the AI agent.
- Audit findings shall be addressed within the timelines in the Audit Policy.

## 4. Compliance
Non-compliance with this policy may result in disciplinary action, up to and including termination of employment or contracts, and legal penalties.

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | DPO | ISMS Owner | Initial version |
| 1.1 | 2026-11-27 | DPO | ISMS Owner | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): GDPR, CCPA and EU AI Act replaced by Indian laws (IT Act, SPDI Rules, CERT-In Directions, DPDP Act and Rules, Companies Act, TRAI commercial SMS rules) and RBI requirements passed down by contract; contractual, IP, records and privacy statements linked to the relevant policies; continuous checks |
| 1.2 | 2026-11-27 | DPO | ISMS Owner | Link to the India regulatory overlay added |
| 1.3 | 2026-11-27 | DPO | ISMS Owner | Reference to the automated validation script added |
