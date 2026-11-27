# Information Security Policy

## Purpose
This Information Security Policy is Vardhaka Pay's top-level commitment to protecting the **confidentiality, integrity, and availability** of the information that small businesses across India, and the people who pay them, trust us with. It aligns with **ISO 27001:2022 (Control A.5.1 — Policies for information security, and Clause 5.2 — Policy)** and supports our goal of preparing for ISO 27001 certification. It is approved by the CEO and communicated to all staff.

---

## Management Commitment
The leadership of Vardhaka Pay Technologies Private Limited commits to:
- Setting information security objectives each year and providing the people, budget and tools to meet them (see the [ISMS Policy](isms_policy.md)).
- Meeting all applicable legal, regulatory and contractual requirements, including the Digital Personal Data Protection Act, 2023, the CERT-In Directions of 2022 and the security requirements of our banking and payment partners.
- Continually improving the ISMS based on risks, incidents, audits and feedback.

---

## Scope
This policy applies to:
- All employees, contractors, interns and third-party suppliers.
- All information assets in the [Assets Register](../run/registers/assets_register.md), including:
  - Customer data (merchant details, payout bank accounts, invoice and payment data).
  - Company data (financial records, HR data, internal documents).
  - Systems and infrastructure (AWS, Google Workspace, GitHub, endpoints, office network).
  - Physical assets (laptops, office equipment).
  - AI systems and models (training data, model weights, prompts, AI-generated outputs).

---

## Policy Statements

### Risk Management
- Risks to information assets shall be **identified, assessed, and treated** in accordance with the **[Risk Assessment Procedure](../risks/risk_assessment_procedure.md)** and the risk appetite in the **[Risk Assessment Policy](risk_assessment_policy.md)**.
- The risk register and its treatment actions shall be reviewed every 12 months or after significant change.

### Access Control
- Access to information assets shall follow the **principle of least privilege**, as defined in the **[Access Control Policy](access_control_policy.md)**.
- **Multi-Factor Authentication (MFA)** is required for every staff account, and phishing-resistant MFA for administrators.
- Access reviews shall be conducted **quarterly**.

### Asset Management
- All information assets shall be **identified, classified, and inventoried** (see the [Asset Management Policy](asset_management_policy.md) and [Data Classification Policy](data_classification_policy.md)).
- Every asset has a named owner.
- Assets shall be **securely disposed of** in accordance with the **[Data Retention and Disposal Policy](data_retention_disposal_policy.md)**.

### Personal Data
- Personal data shall be processed only for clear, lawful purposes and protected with reasonable security safeguards, as defined in the **[Data Protection Policy](data_protection_policy.md)**.

### Incident Management
- All suspected security incidents shall be **reported immediately** to the **CISO** through the Slack `#security` channel or the security on-call.
- Reportable incidents shall be reported to CERT-In within **6 hours** of being noticed.
- The **[Incident Response Plan](../incidents/incident_response_plan.md)** shall be tested **annually**.

### Business Continuity
- Business continuity and disaster recovery plans shall be **tested annually**.
- Critical systems shall have **backups, redundancy and defined recovery time objectives (RTOs)** (see the [Business Continuity Policy](business_continuity_policy.md)).

### Secure Development and AI
- Security is built into every stage of software development (see the [Secure Development Policy](secure_development_policy.md)).
- AI systems are developed and used responsibly under the [AI Management System Policy](../iso42001/policies/aims_policy.md).

### Compliance
- The Company shall comply with all **legal, regulatory, and contractual obligations** related to information security (see the [Compliance Policy](compliance_policy.md)).
- **Internal audits** shall be conducted annually by an independent auditor, and the partner bank's security assessment shall be supported every year.

## Topic-Specific Policies
This policy is supported by the topic-specific policies in the `policies/` directory. Each is listed, with the controls it implements, in the [Statement of Applicability](../statement_of_applicability.md).

## Exceptions
- Exceptions to this policy shall be **documented as a risk in the [Risk Register](../risks/risks_register.md), approved by the CISO (or the CEO for High risks), and reviewed every 12 months**.

---

## Enforcement
- Non-compliance with this policy may result in **disciplinary action**, up to and including termination.

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | CISO | ISMS Owner | Initial version |
| 1.1 | 2026-11-27 | CISO | CEO | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): management commitment, Indian legal obligations, MFA for all staff, CERT-In 6-hour reporting, personal data, secure development and AI statements, exceptions recorded as risks |
