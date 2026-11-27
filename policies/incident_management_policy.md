# Incident Management Policy

## 1. Purpose
This policy establishes the framework for managing information security incidents at Vardhaka Pay. It ensures that incidents are detected, reported, assessed, and resolved in a timely and consistent manner, minimising their impact on the confidentiality, integrity, and availability of information assets, and that Indian reporting deadlines are met. This policy aligns with **ISO 27001:2022 (Controls A.5.24 – A.5.28 and A.6.8)**, which cover:

- **A.5.24** — Information security incident management planning and preparation
- **A.5.25** — Assessment and decision on information security events
- **A.5.26** — Response to information security incidents
- **A.5.27** — Learning from information security incidents
- **A.5.28** — Collection of evidence
- **A.6.8** — Information security event reporting

---

## 2. Scope
This policy applies to:
- All employees, contractors, and third-party suppliers.
- All information assets, systems, and processes operated by or on behalf of the Company.
- All types of information security incidents, including but not limited to:
  - Data breaches and unauthorised access.
  - Merchant account takeover and fraudulent payout changes.
  - Malware infections and ransomware attacks.
  - Denial-of-service attacks.
  - Phishing and social engineering, including fake Vardhaka Pay apps or websites.
  - Physical security breaches affecting information assets.
  - Accidental data loss or disclosure.
  - AI-specific incidents (e.g., harmful or wrong AI output, model failure, prompt injection, data leakage to a model provider).
  - Security incidents at suppliers that affect Company data or services.

---

## 3. Policy Statements

### 3.1 Incident Classification
All security events shall be assessed and classified according to severity:

| **Severity** | **Definition** | **Examples** |
|---|---|---|
| **Low** | Minor impact, no data loss, no regulatory implications. | Blocked phishing email, single failed login burst, minor policy violation. |
| **Medium** | Moderate impact, potential data loss, limited regulatory implications. | Reported phishing click without credential loss, unauthorised access attempt, short *Collect* outage (under 1 hour). |
| **High** | Significant impact, confirmed data loss or payment impact, likely regulatory implications. | Confirmed breach of a single merchant's data, one fraudulent payout change, *Collect* outage over 4 hours. |
| **Critical** | Catastrophic impact, confirmed large data breach or payment fraud, certain regulatory implications. | Mass data exfiltration, compromise of AWS or Google Workspace administrator accounts, ransomware on production. |

### 3.2 Incident Impact Assessment
For each incident, the CISO shall assess impact across the following dimensions:

| **Dimension** | **Description** |
|---|---|
| **Confidentiality** | Whether information was disclosed to unauthorised parties (e.g., data exposed, credentials leaked). |
| **Integrity** | Whether information, payment instructions or systems were altered, corrupted, or destroyed. |
| **Availability** | Whether systems or data became unavailable (e.g., downtime, service disruption). |
| **Regulatory** | Whether the incident triggers legal, regulatory or contractual obligations (CERT-In reporting, DPDP breach intimation, partner notification). |

### 3.3 Reporting
- All employees shall report suspected or confirmed security incidents **immediately** to the **CISO**, through Slack `#security` or the security on-call number in the [Emergency Contacts Register](../run/registers/emergency_contacts_register.md).
- Incidents are recorded in the [Incidents Log](../incidents/incidents_log.md) and documented using the **[Incident Report Template](../incidents/incident_report_template.md)**.
- No employee shall attempt to investigate or remediate an incident without CISO involvement.
- Customers and the public can report security issues to `security@vardhakapay.example`; AI-related concerns can also be reported in the app (see the [AI Management System Policy](../iso42001/policies/aims_policy.md)).

### 3.4 Response
- **Incident acknowledgement interval: 1 hour.** The CISO (or the security on-call) shall acknowledge all reported incidents and external reports within **1 hour**, 24×7.
- Incidents shall be contained, investigated, and resolved in accordance with the **[Incident Response Plan](../incidents/incident_response_plan.md)**.
- Evidence (logs, screenshots, disk images) shall be preserved in a manner that maintains its integrity and chain of custody, in the restricted incident evidence bucket.

### 3.5 External Notification
The CISO decides on notifications with the DPO and records each decision, with times, in the incident report.

| Recipient | When | Deadline | Who |
|-----------|------|----------|-----|
| **CERT-In** | The incident is one of the types listed in Annexure I of the CERT-In Directions (for example, unauthorised access, data breach or leak, malware, attacks on applications, cloud systems, digital payment systems or AI/ML systems) | **Within 6 hours** of noticing it or being told about it | CISO (CERT-In point of contact) |
| **Data Protection Board of India** | Personal data breach | Initial intimation **without delay**; detailed report **within 72 hours** of becoming aware (or longer if the Board allows) — DPDP Rules, applicable from 13 May 2027 and followed now | DPO |
| **Affected Data Principals** | Personal data breach affecting them | **Without delay**, through their account or registered contact | DPO with Customer Success |
| **Affected merchants** | Breach of data Vardhaka Pay processes for them (as Data Processor) | Without delay | DPO with Customer Success |
| **Partner payment aggregator and partner bank** | Incidents affecting payments or payment data | As required by contract | CISO |
| **Police / National Cyber Crime Reporting Portal** | Fraud or other cybercrime | As soon as possible (1930 helpline for financial fraud) | CISO |

### 3.6 Post-Incident Review
- A blameless post-incident review shall be conducted for all **High** and **Critical** incidents within **5 business days** of resolution.
- Lessons learned shall be documented in the incident report, and resulting actions added to the [Actions Register](../run/registers/actions_register.md) and used to improve controls, procedures, training and the [Risk Register](../risks/risks_register.md).

### 3.7 Non-Retaliation
- Employees who report incidents or their own mistakes in good faith are protected from retaliation.
- This protection applies regardless of whether the report results in a confirmed incident.

---

## 4. Roles and Responsibilities
### 4.1 CISO (Owner)
- Maintain and enforce this policy.
- Receive, assess, and classify all reported incidents; act as incident commander for High and Critical incidents.
- Lead containment, investigation, and recovery activities.
- Act as the Company's designated **Point of Contact for CERT-In** and make CERT-In reports.
- Oversee post-incident review process.

### 4.2 DPO
- Decide, with the CISO, whether a personal data breach has occurred and make notifications to the Data Protection Board and Data Principals.

### 4.3 Employees
- Report suspected or confirmed incidents immediately.
- Cooperate fully with the CISO during investigations.
- Preserve potential evidence and avoid actions that could compromise it.

### 4.4 Managers
- Ensure their teams are aware of incident reporting obligations.
- Support the CISO during investigations affecting their area.

---

## 5. Compliance
Non-compliance with this policy, including failure to report incidents, may result in disciplinary action, up to and including termination of employment or contracts, and legal penalties where applicable.

---

## 6. Review and Updates
This policy will be reviewed **annually** or following a significant incident or changes to the regulatory environment.

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | CISO | ISMS Owner | Initial version |
| 1.1 | 2026-11-27 | CISO | ISMS Owner | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): fintech incident examples, explicit 1-hour acknowledgement interval (24×7), external notification table — CERT-In 6 hours (Annexure I types, from the official Directions), Data Protection Board and Data Principals (DPDP Rules), merchants, payment partners, police — DPO role, CERT-In point of contact, external reporting channels |
