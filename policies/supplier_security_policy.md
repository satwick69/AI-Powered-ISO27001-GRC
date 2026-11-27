# Supplier Security and Relationship Management Policy

## 1. Purpose
This policy defines requirements for selecting, engaging, and managing Vardhaka Pay's suppliers to ensure information security, compliance, and continuity of services in alignment with **ISO 27001:2022 (Controls A.5.19 – A.5.22)**, which cover information security in supplier relationships, supplier agreements, ICT supply chain security, and monitoring of supplier services. It also covers ISO 42001 requirements for AI suppliers (A.10.3).

---

## 2. Scope
This policy applies to:
- All third-party suppliers providing goods or services to the Company, as listed in the [Suppliers Register](../run/registers/suppliers_register.md).
- All employees, contractors, and stakeholders involved in supplier relationships.

### 2.1 Supplier Tiers

| Tier | Definition | Examples |
|------|------------|----------|
| **Critical** | Processes TLP:AMBER or TLP:RED data at scale, or its failure stops payments | AWS, the partner payment aggregator, the partner bank |
| **Standard** | Processes Company or customer data in a limited way | Google Workspace, GitHub, SMS provider, GST Suvidha Provider |
| **Low** | No access to Company or customer data | Office supplies |

---

## 3. Supplier Selection and Evaluation
- Suppliers shall be vetted based on their security practices, compliance with relevant regulations and standards (e.g., ISO 27001, SOC 2, PCI DSS for payment suppliers), and alignment with Company requirements, **before** any Company data is shared.
- The evaluation process includes:
  - Review of the supplier's information security policies and certifications (or assurance reports such as SOC 2).
  - Confirmation of **where data is stored and processed**; TLP:AMBER and TLP:RED data must stay in India unless the DPO approves otherwise.
  - Completion of the **[Supplier Security Review Template](../procedures/supplier_security_review_template.md)**.
  - Disclosure of whether the supplier uses AI systems to process Company data, and if so, the purpose, data handling practices, and any AI sub-processors involved. Suppliers providing AI systems shall additionally describe their model governance and data retention practices, and confirm whether Company data is used to train models.
- Critical suppliers are approved by the COO and CISO; other suppliers by the CISO.

**Approved Suppliers**: listed in the [Suppliers Register](../run/registers/suppliers_register.md) (for example, **Bitwarden (Managed Service)** for password management).

---

## 4. Contractual Obligations
All supplier agreements shall include clauses addressing:
- Information security requirements and responsibility to protect Company data.
- Data protection and confidentiality, and prohibition on sharing data with third parties without written consent. Where the supplier is a **Data Processor** under the DPDP Act, a valid contract defining its processing on Vardhaka Pay's behalf (section 8(2) of the DPDP Act).
- Incident reporting **without undue delay**, and in any case within **24 hours** of discovery; **within 6 hours** for critical suppliers, so that Vardhaka Pay can meet the CERT-In 6-hour reporting deadline.
- The Company's right to audit supplier security practices annually or as needed. Hyperscale providers that do not allow individual customer audits (for example AWS, Google, GitHub) may instead provide current independent assurance reports (ISO 27001 certificate, SOC 2 Type 2) covering the services used.
- Data location (India for TLP:AMBER and TLP:RED data) and log retention that supports CERT-In requests.
- Compliance with applicable laws and standards.
- Prohibition on using AI systems to process Company data without explicit written consent.
- **For AI suppliers**: no training on Company data without consent, data retention limits, documentation of the AI system (model cards or equivalent), notification of significant model changes (or the ability to pin a model version), and AI-specific audit rights or independent assurance reports that cover the AI service. These terms are recorded in the supplier review.

---

## 5. Data Protection and Access Management
- Suppliers shall implement appropriate technical and organizational measures to protect Company data.
- Suppliers shall encrypt all data in transit and at rest using industry-standard protocols.
- Suppliers shall apply least-privilege access controls and revoke access promptly when no longer required.
- Suppliers shall use multi-factor authentication (MFA) for all remote access to Company systems.
- Suppliers receive only the data they need (for example, the SMS provider receives phone numbers and message text only).

---

## 6. Ongoing Relationship Management
- **Review frequency: every 12 months.** Every supplier in the Suppliers Register shall be reviewed at least every 12 months, and its `Next review` date set no more than 12 months after the last review. Critical suppliers are also reviewed after any significant incident or change of service.
- Reviews cover performance, security posture (renewed certifications and reports), incidents, and compliance with contractual obligations.
- The partner payment aggregator and AWS are monitored continuously through their status pages and security bulletins (see the [Security Feeds Register](../run/registers/security_feeds_register.md)).
- Suppliers shall provide evidence of compliance with this policy upon request.

---

## 7. ICT Supply Chain
- Software components (open-source libraries, container images, CI actions) are part of the supply chain and are controlled through the [Secure Development Policy](secure_development_policy.md) (dependency scanning, pinned versions, SBOM).

---

## 8. Termination of Relationships
Procedures for secure termination of supplier relationships shall cover:
- Data handling: return or certified destruction of Company data, confirmed in writing.
- Removal of the supplier's access and credentials.
- Asset recovery.
- Transition of services to minimize disruption (an exit plan is kept for each critical supplier).

---

## 9. Non-Compliance
Non-compliance with this policy may result in termination of supplier contracts or legal action.

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | COO | ISMS Owner | Initial version |
| 1.1 | 2026-11-27 | COO | ISMS Owner | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): supplier tiers, India data location, DPDP Data Processor contracts, 6-hour incident notice for critical suppliers (CERT-In), AI supplier terms and audit rights, explicit 12-month review frequency, ICT supply chain, exit plans |
| 1.2 | 2026-11-27 | COO | ISMS Owner | Independent assurance reports accepted instead of individual audits for hyperscale providers; model version pinning accepted as notice of model changes |
