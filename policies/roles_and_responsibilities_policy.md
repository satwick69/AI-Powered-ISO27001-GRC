# Roles and Responsibilities Policy

> **Fictional organisation.** All names in this policy are fictional and are used to make the example realistic.

## 1. Purpose
This policy defines the roles and responsibilities for information security within Vardhaka Pay Technologies Private Limited ("the Company") to ensure accountability and compliance with **ISO 27001:2022 (Clause 5.3, and Controls A.5.2 — Information security roles and responsibilities, A.5.3 — Segregation of duties, and A.5.4 — Management responsibilities)**.

## 2. Scope
This policy applies to all employees, contractors, and third parties involved in the implementation, maintenance, and oversight of the Information Security Management System (ISMS), as scoped in the [ISMS Policy](isms_policy.md).

## 3. Organisation Overview

Vardhaka Pay has about 85 staff:

| Team | People | Reports to |
|------|--------|------------|
| Founders (CEO, CTO) | 2 | Board |
| Engineering (platform, mobile, payments integration, SRE) | 40 | CTO |
| Data & AI | included in Engineering | CTO |
| Product and Design | 8 | CEO |
| Customer Success | 15 | COO |
| Sales and Growth | 10 | Head of Growth |
| Finance, People (HR) and Legal | 7 | COO |
| Security and IT | 3 | COO (CISO has a direct line to the CEO for security matters) |

## 4. Role Holders

The role titles below are used as **Owner** and **Approver** in the Changelog of every ISMS document.

| Role | Held by (fictional) | Deputy |
|------|---------------------|--------|
| CEO | Kavya Raman, CEO & Co-founder | CTO |
| CTO | Rohan Iyer, CTO & Co-founder | Engineering Manager, Platform |
| COO / ISMS Owner | Meera Kulkarni, Chief Operating Officer | CISO |
| CISO | Vikram Nair, Head of Information Security | Security Engineer |
| DPO | Farah Siddiqui, Head of Legal & Compliance | COO |
| CPO | Neha Joshi, Head of People | COO |
| CMO | Aditya Bose, Head of Growth | CEO |
| Head of Data & AI | Sanjana Reddy, Head of Data & AI | CTO |
| Security Engineer | Arun Thomas | CISO |
| IT Administrator | Divya Menon | Security Engineer |

Every role has a named deputy so that no security activity stops when one person is unavailable.

---

## 5. Roles and Responsibilities
### 5.1 Executive Leadership
#### **CEO (Chief Executive Officer)**
- Provide overall leadership and resources for the ISMS, including the annual security budget.
- Approve the ISMS Policy and other top-level policies and strategic decisions.
- Accept, or reject, risks that are above the Company's risk appetite.
- Chair the annual management review.
- Ensure alignment between business objectives and information security.

#### **COO (Chief Operating Officer)**
- Act as **ISMS Owner** (see 5.2).
- Oversee the implementation of security policies and procedures across operations, Customer Success, Finance and People.
- Own supplier security reviews and contracts with the partner payment aggregator and partner bank.
- Coordinate with the CISO to address security risks.

#### **CMO (Chief Marketing Officer) — held by the Head of Growth**
- Ensure marketing activities comply with the DPDP Act, including consent for marketing messages.
- Oversee the protection of customer data used in marketing campaigns and marketing tools.
- Collaborate with the DPO to address customer privacy concerns.

---

### 5.2 Information Security Leadership
#### **ISMS Owner — held by the COO**
- Act as the primary point of contact for the ISMS and be accountable for it to the CEO.
- Run the Information Security Steering Committee every quarter.
- Coordinate internal audits (performed by an independent external auditor) and management reviews.
- Monitor the effectiveness of the ISMS against its objectives and drive continual improvement.
- Approve ISMS documents and ensure they are reviewed every 12 months.

#### **CISO (Chief Information Security Officer) — held by the Head of Information Security**
- Lead the day-to-day implementation and operation of the ISMS.
- Lead incident response, including reporting to CERT-In within 6 hours and notifying the partner aggregator.
- Run the risk assessment, threat intelligence, phishing simulations and security monitoring.
- Represent the Company in the partner bank's annual security assessment.
- Report on security performance to the Steering Committee, with a direct line to the CEO.

#### **DPO (Data Protection Officer) — held by the Head of Legal & Compliance**
- Ensure compliance with the Digital Personal Data Protection Act, 2023 and the DPDP Rules, 2025.
- Act as the published contact for questions and grievances from Data Principals (people whose personal data the Company processes).
- Lead personal data breach notifications to the Data Protection Board of India and affected people, together with the CISO.
- Oversee data protection impact assessments and privacy notices.
- Monitor compliance with the **[Data Protection Policy](data_protection_policy.md)** and maintain the [Emergency Contacts Register](../run/registers/emergency_contacts_register.md).

The DPO title is used voluntarily: under the DPDP Act a Data Protection Officer is mandatory only for Significant Data Fiduciaries, which Vardhaka Pay has not been designated as.

---

### 5.3 Technical Leadership
#### **CTO (Chief Technology Officer)**
- Oversee the implementation of technical security controls across AWS, GitHub and the product.
- Ensure secure development practices are followed and enforced in CI/CD.
- Own backups, patching, availability and access reviews for engineering systems.
- Approve significant changes to IT infrastructure and systems.
- Collaborate with the CISO to address technical risks.

#### **Head of Data & AI**
- Own the AI systems register and ensure every AI system has an impact assessment.
- Govern the in-house forecasting model and the use of the third-party LLM, following the [AI Management System Policy](../iso42001/policies/aims_policy.md).
- Ensure customer data sent to AI models is minimised and covered by supplier terms.

#### **Engineering Managers**
- Ensure their teams follow the secure development and change management policies.
- Review and approve access requests for their team members.

---

### 5.4 Security and IT Operations
#### **Security Engineer**
- Operate security tooling: vulnerability scanning, secret scanning, cloud security posture, log monitoring.
- Run the technical compliance checks in the `checks/` directory and record results.
- Deputise for the CISO.

#### **IT Administrator**
- Manage Google Workspace accounts, laptops (MDM) and SaaS tools.
- Create and remove accounts according to approved requests and the [Onboarding and Offboarding Procedure](../procedures/onboarding_offboarding_procedure.md).

---

### 5.5 Human Resources
#### **CPO (Chief People Officer) — held by the Head of People**
- Ensure employees complete information security training within 30 days of joining and every year.
- Oversee background verification and onboarding/offboarding processes.
- Ensure confidentiality agreements are signed before access is given.
- Collaborate with the CISO to address human resource security risks.

---

### 5.6 Information Security Steering Committee
- **Members:** CEO, CTO, COO (chair, as ISMS Owner), CISO, Head of Legal & Compliance.
- **Meets:** every quarter, and within 48 hours after a high-severity incident.
- **Decides:** risk treatment priorities, security investments, objective tracking, and escalations to the CEO.

### 5.7 All Employees and Contractors
- Follow the information security policies and the [Acceptable Use Policy](acceptable_use_policy.md).
- Complete security training.
- Report suspected security events, phishing or fraud immediately in the Slack `#security` channel or to the CISO.

---

### 5.8 Policy Owners
Each information security policy has a designated **owner** responsible for its maintenance, implementation, and review. The owner is identified in the Changelog at the end of each policy document, using the role titles in Section 4.

---

## 6. Responsibility Matrix (RACI)

R = Responsible (does the work), A = Accountable (answers for it), C = Consulted, I = Informed.

| Activity | CEO | ISMS Owner (COO) | CISO | CTO | DPO | CPO | Head of Data & AI |
|----------|-----|------------------|------|-----|-----|-----|-------------------|
| Approve ISMS Policy | A | R | C | C | C | I | I |
| Risk assessment and treatment | I | A | R | C | C | I | C |
| Accept risks above appetite | A | R | C | C | C | — | — |
| Incident response | I | A | R | R | C | — | C |
| CERT-In reporting (6 hours) | I | A | R | C | C | — | — |
| Personal data breach notification | I | A | C | C | R | — | — |
| Access reviews | — | A | C | R | — | — | — |
| Security training | — | A | C | — | C | R | — |
| Supplier security reviews | — | A/R | C | C | C | — | C |
| Internal audit coordination | I | A/R | C | C | C | — | — |
| Management review | A | R | C | C | C | I | I |
| AI impact assessments | — | A | C | C | C | — | R |

## 7. Segregation of Duties (A.5.3)

Conflicting duties are split between different people so that no single person can make a harmful change, or hide a mistake, alone.

| Duty | Rule |
|------|------|
| Code changes to production | The author of a pull request cannot approve or merge it; at least one other engineer must review it (enforced by GitHub branch protection). |
| Payout and bank account changes | A change to a merchant's payout bank account needs verification by a second Customer Success team member before it takes effect. |
| Access requests | The person requesting access cannot approve it. The IT Administrator cannot approve their own access; the CISO approves it instead. |
| Privileged AWS access | Production administrator access is time-limited and approved by the CTO or CISO; the requester cannot approve. |
| Audit | Internal audits are performed by an independent external auditor, so the CISO does not audit their own work. |
| Risk acceptance | The risk owner cannot accept a risk above the risk appetite; only the CEO can. |

Where segregation is not possible because of the team's size, a compensating control is used (for example, activity logging with review by another person) and recorded in the [Risk Register](../risks/risks_register.md).

---

## 8. Compliance
Non-compliance with this policy may result in disciplinary action, up to and including termination of employment or contracts.

## 9. Review and Updates
This policy will be reviewed every 12 months or after significant changes to organisational structure or roles.

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | ISMS Owner | ISMS Owner | Initial version |
| 1.1 | 2026-11-27 | ISMS Owner | CEO | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): organisation overview, fictional role holders with deputies, new roles (Head of Data & AI, Security Engineer, IT Administrator, Engineering Managers, Steering Committee), DPDP Act duties for the DPO, RACI matrix and concrete segregation-of-duties rules |
