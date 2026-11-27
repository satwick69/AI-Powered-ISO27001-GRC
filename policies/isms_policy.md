# Information Security Management System (ISMS) Policy

> **Fictional organisation.** Vardhaka Pay Technologies Private Limited is fictional. This policy is a
> realistic example written for a portfolio project; it does not describe a real company.

## 1. Purpose
This document defines the overarching policy governing the Information Security Management System (ISMS) of **Vardhaka Pay Technologies Private Limited** ("Vardhaka Pay" or "the Company"). It serves as the master policy for information security, providing the framework within which all other information security policies, procedures, and controls operate.

This policy is aligned with **ISO 27001:2022 (Clauses 4, 5, 6, 7, 8, 9 and 10)** and supports the Company's commitment to protecting the confidentiality, integrity, and availability of the information entrusted to it by small businesses across India and by the people who pay them.

---

## 2. Introduction & Objectives

Vardhaka Pay is committed to establishing, implementing, maintaining, and continually improving its ISMS in accordance with ISO 27001:2022. The Company is **preparing for** ISO 27001 certification; it is **not certified**.

The information security objectives below apply to the **current annual period: financial year 2026-27 (1 April 2026 – 31 March 2027)**. They are measurable, owned, and reviewed at each management review (Section 10), where the objectives for the next period are set.

| # | Objective | Target | How it is measured | Owner |
|---|-----------|--------|--------------------|-------|
| O1 | Protect customer personal data and payment instructions | Zero critical or high-severity incidents affecting customer personal data or payment instructions | [Incidents log](../incidents/incidents_log.md) severity | CISO |
| O2 | Meet Indian incident-reporting deadlines | 100% of reportable incidents reported to CERT-In within 6 hours of being noticed | Incident records: time noticed vs time reported | CISO |
| O3 | Reach certification readiness | Internal audit and management review completed, with all major nonconformities closed, by 31 March 2027 | [Audit log](../run/logs/audit_log.md), [actions register](../run/registers/actions_register.md) | ISMS Owner |
| O4 | Security-aware staff | 100% of staff complete awareness training within 30 days of joining and every year; phishing-simulation click rate below 5% | [Training log](../run/logs/training_log.md) | CPO |
| O5 | Strong access control | MFA on 100% of accounts in Google Workspace, AWS and GitHub; zero orphaned accounts found in quarterly access reviews | [Access review log](../run/logs/access_review_log.md) | CTO |
| O6 | Fast patching | At least 95% of critical vulnerabilities on internet-facing systems fixed within 7 days | Vulnerability scan results | CTO |
| O7 | Reliable payments service | 99.9% monthly availability for *Vardhaka Collect*; 99.5% for other products | Uptime monitoring | CTO |
| O8 | Recoverable data | One successful restore test per quarter for the production database | [Backup restore test log](../run/logs/backup_restore_test_log.md) | CTO |
| O9 | Responsible AI | 100% of AI systems listed in the AI systems register with a completed impact assessment | [AI systems register](../run/registers/ai_systems_register.md) | Head of Data & AI |
| O10 | Partner trust | Pass the partner bank's annual security assessment with no open high-severity findings | Assessment report and actions register | CISO |

---

## 3. Context of the Organisation

Vardhaka Pay was founded in 2021 and is headquartered in Bengaluru, Karnataka. It has about 85 staff and serves about 12,000 micro, small and medium enterprises (MSMEs) across India. All customers and operations are in India.

The Company offers three products:

| Product | What it does | Information security relevance |
|---------|--------------|--------------------------------|
| **Vardhaka Invoice** | GST-compliant invoicing on web and mobile | Stores customers' business details (GSTIN, PAN, contact details) and their buyers' names, phone numbers and addresses |
| **Vardhaka Collect** | Payment links, UPI QR codes and automatic matching of payments to invoices | Money moves through a **licensed partner payment aggregator** regulated by the Reserve Bank of India (RBI). Vardhaka Pay never receives or stores card numbers. It stores merchants' bank account details for payouts and payment status data. |
| **Vardhaka Insights** | AI cash-flow forecasting and AI extraction of data from uploaded invoices | Uses an in-house forecasting model and a third-party large language model (LLM); see the [AI Management System Policy](../iso42001/policies/aims_policy.md) |

The platform runs on Amazon Web Services (AWS) in the Mumbai region, with disaster recovery in the Hyderabad region, so that customer and payment data stays in India. Staff sign in through Google Workspace with single sign-on and multi-factor authentication. Code is stored in GitHub and deployed through GitHub Actions. Staff use company-managed MacBooks.

The ISMS has been designed to reflect the Company's size, risk profile, and operational context, balancing security requirements with business agility. The Company's risk appetite is **very low** for breaches of customer data, errors in payment instructions and regulatory breaches, and **moderate** for short outages of features not involved in payments (see the [Risk Assessment Policy](risk_assessment_policy.md)).

---

## 4. Internal & External Issues

The following issues are considered in defining the scope and objectives of the ISMS.

### 4.1 Internal Issues

| Issue | Impact on ISMS |
|-------|----------------|
| Small security team (3 people for ~85 staff) | Security roles are combined; automation and clear ownership are essential; key-person risk must be managed |
| Fast growth and frequent releases (several deployments a day) | Security must be built into development and CI/CD (DevSecOps) rather than added at the end |
| Hybrid working (Bengaluru office and home) | Strong endpoint management, MFA and secure remote access are required |
| Full reliance on AWS and SaaS tools | The shared responsibility model must be understood and managed for each provider |
| Use of AI, including a third-party LLM, on customer documents | AI-specific risks (data leakage to the model provider, wrong outputs) must be assessed and governed |
| Early-stage security maturity | Policies and controls are being progressively implemented; this ISMS is the first structured programme |

### 4.2 External Issues

| Issue | Impact on ISMS |
|-------|----------------|
| **Digital Personal Data Protection Act, 2023** and **DPDP Rules, 2025** (notified November 2025, obligations phased in over 18 months) | Vardhaka Pay is a *Data Fiduciary*. It needs lawful grounds and notices for processing, reasonable security safeguards, breach notification to the Data Protection Board and to affected people, and a grievance contact |
| **CERT-In Directions of 28 April 2022** (issued under section 70B(6) of the Information Technology Act, 2000) | Specified cyber incidents must be reported to CERT-In within 6 hours of being noticed; logs of ICT systems must be kept for a rolling 180 days within India |
| **RBI requirements passed down by the partner bank and payment aggregator** (including the RBI Master Direction on Outsourcing of IT Services, 2023, and the requirement to store payment system data in India) | Vardhaka Pay is not itself regulated by RBI, but contracts require security controls, data localisation, incident notification and a right to audit |
| Fraud and cyber threats in Indian digital payments (phishing, UPI fraud, account takeover, SIM swap) | Strong authentication, fraud monitoring and customer awareness are required |
| Customer and partner due diligence | Partners and larger customers ask for evidence of an ISMS and ISO 27001 alignment |
| Third-party and supply chain risks (AWS, SaaS tools, LLM provider, partner aggregator) | Suppliers must be assessed and bound by security clauses |
| Climate change (ISO/IEC 27001:2022/AMD 1:2024) | Relevant: monsoon flooding in Bengaluru can block office access, and extreme weather can affect power and connectivity. Mitigated by remote working capability and multi-zone cloud hosting; assessed in the risk process |
| Evolving AI governance guidance in India | AI use is governed through ISO 42001 practices so the Company can adapt as guidance develops |

The detailed legal requirements, with their sources, are maintained in the [India regulatory overlay](../india/statement_of_applicability_india.md).

---

## 5. Interested Parties

The following interested parties have been identified as having requirements relevant to information security.

| Interested Party | Key Requirements |
|-----------------|-----------------|
| MSME customers | Confidentiality and integrity of their business and payment data; an always-available collections service; evidence of security |
| Customers' buyers and payers (individuals) | Their personal data used only for the stated purpose and protected; notified if a breach affects them (DPDP Act) |
| Partner payment aggregator and partner bank | Contractual security controls, data storage in India, prompt incident notification, right to audit, annual security assessment |
| Employees and contractors | Clear security policies; a safe working environment; protection of their own personal data |
| Data Protection Board of India | Compliance with the DPDP Act and Rules, including breach intimation |
| CERT-In (Indian Computer Emergency Response Team) | Incident reporting within 6 hours; logs available on request |
| Law enforcement (state police cyber cells, National Cyber Crime Reporting Portal) | Cooperation in investigations of fraud and cybercrime |
| Special interest groups (CERT-In advisories, industry and security communities) | Threat intelligence sharing; awareness of emerging vulnerabilities and best practices |
| Cloud, SaaS and AI suppliers (AWS, Google, GitHub, LLM provider) | Clear contractual security obligations; timely incident notification |
| Investors and board of directors | Adequate risk management; business continuity; regulatory compliance |
| Future certification body | Conformity with ISO 27001:2022 requirements |

### 5.1 Contact with Authorities
The ISMS Owner and CISO are responsible for maintaining appropriate contacts with relevant authorities: CERT-In, the Data Protection Board of India, and law enforcement (local police cyber cell and the National Cyber Crime Reporting Portal). These contacts shall be activated in the event of a significant security incident, personal data breach, or when required by applicable law. Contact details are kept in the [Emergency Contacts Register](../run/registers/emergency_contacts_register.md), maintained by the DPO (Head of Legal & Compliance) and reviewed annually.

### 5.2 Contact with Special Interest Groups
The CISO is responsible for maintaining engagement with relevant security special interest groups, such as CERT-In advisories, fintech industry security forums, and professional security communities. This ensures the Company remains informed of emerging threats, vulnerabilities, and security best practices. Threat intelligence gathered through these channels is recorded in the [Threat Intelligence Log](../run/logs/threat_intel_log.md) and feeds into the risk assessment process. Followed sources are listed in the [Security Feeds Register](../run/registers/security_feeds_register.md).

---

## 6. Dependencies & Interfaces

The ISMS does not operate in isolation. It interfaces with the following internal functions and external parties:

- **Legal & Compliance**: DPDP Act compliance, regulatory monitoring, contract review, NDA management, grievance handling.
- **People (HR)**: Background verification, onboarding, offboarding, training, and disciplinary processes.
- **Engineering, Data & AI, and IT**: Implementation of technical controls, patch management, secure development, AI model governance.
- **Finance & Procurement**: Supplier assessment and contractual security requirements.
- **Customer Success**: Handling customer requests and reporting suspected fraud or security events.
- **Executive Leadership**: Resource allocation, risk acceptance, and strategic alignment.
- **Partner payment aggregator and partner bank**: Payment processing, joint incident handling, audits.
- **AWS and SaaS providers**: Shared responsibility, security configurations, and incident coordination.

---

## 7. Scope of the ISMS

### 7.1 In Scope

**Systems**
- The Vardhaka Pay platform: web application, Android and iOS apps, and public APIs for Vardhaka Invoice, Vardhaka Collect and Vardhaka Insights.
- AWS environment in Mumbai (ap-south-1, production) and Hyderabad (ap-south-2, disaster recovery).
- Internal tools: GitHub and GitHub Actions, Google Workspace, Slack, Jira, monitoring and logging.
- AI systems: the in-house cash-flow forecasting model and the third-party LLM used for invoice extraction.
- Customer data, payment status data, merchants' bank account details, and user accounts.
- Company-managed laptops and the Bengaluru office network.

**People**
- All ~85 employees, including the 3-person security and IT team.
- Contractors and interns with access to Company systems.
- Third-party suppliers with access to systems or data.

**Locations**
- Bengaluru head office.
- Remote workstations (employees working from home).
- AWS cloud regions in Mumbai and Hyderabad (logical controls; shared responsibility).

### 7.2 Out of Scope
- **Physical security of AWS data centres** — operated by AWS under its own certified controls (shared responsibility model); AWS assurance reports are reviewed as part of supplier management.
- **Payment card data** — card payments are handled entirely by the partner payment aggregator; Vardhaka Pay never receives card numbers.
- Physical security of employee home offices.
- Personal devices not used for work.

### 7.3 Justification
The ISMS covers all digital assets and processes that support Vardhaka Pay's products, plus the physical security of the Bengaluru office. AWS data centres are excluded because AWS, not Vardhaka Pay, controls them; the dependency is managed through supplier management. Card data is excluded because it never enters Vardhaka Pay's systems; this keeps the Company out of scope for handling card data directly. Remote working locations are included for logical and endpoint controls only, because the physical security of homes is outside the Company's control.

---

## 8. Locations

The ISMS applies to the following locations:

| Location | Type | In Scope |
|----------|------|----------|
| Bengaluru head office | Primary place of business | Full scope (physical and logical) |
| Remote working locations | Employee home offices | Logical and endpoint security controls only |
| AWS Mumbai (ap-south-1) | Production cloud region | Logical controls; shared responsibility with AWS |
| AWS Hyderabad (ap-south-2) | Disaster recovery cloud region | Logical controls; shared responsibility with AWS |

---

## 9. Governance

| Role | Accountability | Name (fictional) |
|------|---------------|------------------|
| **CEO** | Executive oversight; approves the ISMS Policy; accepts risks above the risk appetite | Kavya Raman, CEO & Co-founder |
| **ISMS Owner** | Overall accountability for the ISMS | Meera Kulkarni, Chief Operating Officer |
| **CISO** | Technical and operational implementation | Vikram Nair, Head of Information Security |
| **Information Security Steering Committee** | Quarterly oversight of risks, incidents and objectives | CEO, CTO, COO, CISO, Head of Legal & Compliance |
| **All employees and contractors** | Comply with information security policies and report security events | — |

The ISMS Owner and CISO roles are held by different people so that the person who runs security day to day is not the only person judging whether it works. Full role definitions are documented in the **[Roles and Responsibilities Policy](roles_and_responsibilities_policy.md)**.

**Resources (Clause 7.1).** The ISMS is resourced with a 3-person security and IT team, an annual security budget approved by the CEO, and an external auditor for internal audits. Resource adequacy is reviewed at every management review.

---

## 10. Executive Management Review

**Management review interval: 12 months.** The executive team conducts a formal **management review of the ISMS** at least once every 12 months, and the Information Security Steering Committee meets every quarter in between. The review covers:

- Results of internal audits and security assessments, including the partner bank's assessment.
- Status of actions from previous reviews.
- Feedback from interested parties, including customers, partners and regulators.
- Risk assessment results and treatment plan status.
- Performance against information security objectives (Section 2).
- Incidents, including any reported to CERT-In or the Data Protection Board.
- Changes in internal and external context that may affect the ISMS, including new regulations.
- Opportunities for continual improvement.
- Resource adequacy.

Outputs of the management review include decisions on ISMS improvements, resource allocations, and updates to policies or objectives. Review minutes are recorded using the [Management Review Template](../procedures/management_review_template.md) and retained.

---

## 11. Activities of the ISMS

The ISMS operates through the following recurring activities:

| Activity | Frequency | Owner |
|----------|-----------|-------|
| Risk assessment review | Annual (or after significant change) | ISMS Owner |
| Internal audit | Annual | ISMS Owner / CISO (see [audit_policy.md](audit_policy.md)) |
| Management review | Annual (every 12 months) | CEO / ISMS Owner |
| Information Security Steering Committee | Quarterly | ISMS Owner |
| Policy and documented information review | Annual (every 12 months, or after significant change) | Policy owners / ISMS Owner |
| Security awareness training | On joining (within 30 days) + annual refresh | CPO |
| Phishing simulation | Quarterly | CISO |
| Supplier security review | Annual | COO |
| Partner bank security assessment | Annual | CISO |
| Backup and recovery testing | Quarterly | CTO |
| Incident response exercise, including a CERT-In 6-hour reporting drill | Annual | CISO |
| Log retention check (180 days, stored in India) | Quarterly | CISO |
| Vulnerability scanning and patching | Ongoing | CTO |
| Access rights review | Quarterly | CTO |
| AI system impact assessment review | Annual (or before a significant AI change) | Head of Data & AI |

---

## 12. Description of Activities

### 12.1 Risk Assessment
Risks to the confidentiality, integrity, and availability of information are identified, assessed, and treated in accordance with the **[Risk Assessment Policy](risk_assessment_policy.md)** and **[Risk Assessment Procedure](../risks/risk_assessment_procedure.md)**. Results are documented in the **[Risk Register](../risks/risks_register.md)**.

### 12.2 Internal Audit
Internal audits verify that the ISMS is implemented and maintained effectively and in conformance with ISO 27001:2022. Because the security team is small, internal audits are carried out by an independent external auditor so that no one audits their own work. Findings are reported to executive management and tracked to resolution.

### 12.3 Policy and Documented Information Management
**Review frequency: every 12 months.** All ISMS policies and documented information (procedures, plans, templates, registers, and records) are reviewed at least every 12 months, or sooner after a significant change. Policy owners are responsible for initiating reviews and obtaining approval from the ISMS Owner. Documented information is stored as markdown in a git repository: every change is a reviewed commit, which gives version control, access control and an audit trail. Version history is also kept in the Changelog of each document.

### 12.4 Security Awareness Training
All employees complete information security awareness training within 30 days of joining and at least annually thereafter, as defined in the **[Employee Training Procedure](../procedures/employee_training_procedure.md)**. Training covers payment fraud, phishing, DPDP Act duties and safe use of AI tools.

### 12.5 Incident Management
Security incidents are managed in accordance with the **[Incident Management Policy](incident_management_policy.md)** and **[Incident Response Plan](../incidents/incident_response_plan.md)**. Reportable incidents are reported to CERT-In within 6 hours, personal data breaches are notified to the Data Protection Board and affected people, and the partner aggregator is informed as required by contract.

### 12.6 Supplier Management
Third-party suppliers with access to Company systems or data are assessed for security risks in accordance with the **[Supplier Security Policy](supplier_security_policy.md)**.

### 12.7 Nonconformity and Corrective Actions
Nonconformities identified from any source (audits, incidents, management reviews, partner assessments, or employee feedback) shall be recorded, root-caused, and resolved by the responsible owner. Corrective actions are tracked in the [Actions Register](../run/registers/actions_register.md) by the ISMS Owner and reported at the next management review. Audit-related nonconformities follow the process defined in the **[Audit Policy](audit_policy.md)**.

### 12.8 Performance Monitoring and Measurement
The ISMS Owner monitors and measures information security performance against the objectives in Section 2. Key inputs include audit results, incident metrics, vulnerability scan outcomes, access review findings, training completion and phishing-simulation rates, and the results of the compliance checks in the `checks/` directory. Results are reported quarterly to the Steering Committee and consolidated at the annual management review.

### 12.9 Continual Improvement
Improvement opportunities are identified from all ISMS activities, including audits, incidents, risk assessments, management reviews, and performance monitoring. The ISMS Owner records them in the [Actions Register](../run/registers/actions_register.md), prioritises them based on risk and impact, and tracks their implementation. Progress is reviewed at each management review to ensure the ISMS remains effective, relevant, and aligned with the Company's objectives.

### 12.10 Communication
Internal and external communication about information security follows this plan (Clause 7.4):

| What | Who communicates | To whom | When | How |
|------|------------------|---------|------|-----|
| Policies and changes to them | ISMS Owner | All staff | On approval | Slack announcement and link to the repository |
| Security alerts and phishing warnings | CISO | All staff | As needed | Slack `#security` channel |
| ISMS performance | ISMS Owner | Steering Committee, Board | Quarterly | Steering Committee pack |
| Reportable incidents | CISO | CERT-In | Within 6 hours | CERT-In reporting channels |
| Personal data breaches | DPO | Data Protection Board, affected people | Without delay, as required by the DPDP Rules | Board's online channel; email or SMS |
| Incidents affecting payments | CISO | Partner aggregator and partner bank | As required by contract | Agreed incident contacts |
| Security questions from customers | CISO / Customer Success | Customers | On request | Support channel; security overview |

---

## 13. Risks of the ISMS

The following risks to the effective operation of the ISMS have been identified:

| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|------------|
| Insufficient resources allocated to security as the Company grows | Medium | High | Resource review at each management review; security budget tied to headcount |
| Key person dependency (CISO) in a 3-person team | High | High | Documented processes in git; Security Engineer trained as deputy; external auditor support |
| Low security awareness among fast-growing staff | Medium | High | Training within 30 days of joining; quarterly phishing simulations |
| Missing the 6-hour CERT-In reporting window | Medium | High | Pre-written report template, 24×7 on-call, annual drill |
| Scope creep or unmanaged changes from rapid releases | Medium | High | Change management policy enforced through GitHub pull requests |
| Failure to keep policies up to date with new regulations (DPDP Rules phase-in) | Medium | Medium | Annual review cycle; DPO tracks regulatory changes |

---

## 14. Opportunities of the ISMS

The following opportunities have been identified through the operation of the ISMS:

- **Partner and customer trust**: A working ISMS makes the partner bank's annual assessment easier and helps win larger MSME and enterprise customers. ISO 27001 certification, once achieved, would strengthen this further.
- **Reduced incident and fraud impact**: Mature detection and response reduce the financial and reputational cost of incidents and payment fraud.
- **Regulatory readiness**: One structured system covers ISO 27001, the DPDP Act and CERT-In Directions together.
- **Responsible AI as a differentiator**: Governing AI under ISO 42001 practices builds customer confidence in Vardhaka Insights.
- **Operational efficiency**: Documented processes and automated checks reduce ad-hoc decisions and improve consistency.

---

## 15. Compliance
Non-compliance with this policy may result in disciplinary action, up to and including termination of employment or contracts.

## 16. Review and Updates
This policy will be reviewed every 12 months or following significant changes to the organisation, its context, applicable law, or the threat landscape.

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | ISMS Owner | ISMS Owner | Initial version |
| 1.1 | 2026-11-27 | ISMS Owner | CEO | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): measurable FY 2026-27 objectives, Indian context and regulations (DPDP Act, CERT-In, RBI flow-down), interested parties, scope with justified exclusions, fictional governance names, Steering Committee, communication plan, ISMS risks and opportunities |
| 1.2 | 2026-11-27 | ISMS Owner | CEO | Link to the India regulatory overlay added |
