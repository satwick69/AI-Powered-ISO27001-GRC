# AI Management System (AIMS) Policy

> **Fictional organisation.** Vardhaka Pay Technologies Private Limited is fictional. This policy is a realistic
> example written for a portfolio project.

## 1. Purpose
This document defines the overarching policy governing the AI Management System (AIMS) of **Vardhaka Pay Technologies Private Limited** ("Vardhaka Pay"). It serves as the master policy for responsible AI, providing the framework within which all other AI-related policies, procedures, and controls operate.

This policy is aligned with **ISO 42001:2023 (Clauses 4, 5, 6, 7, 8, 9 and 10)** and supports the Company's commitment to developing, deploying, and using AI systems in a responsible, transparent, and accountable manner. The AIMS is an overlay on the ISMS: it reuses the ISMS risk register, incident process, supplier process and training, and adds only what AI needs.

---

## 2. Introduction & Objectives

Vardhaka Pay is committed to establishing, implementing, maintaining, and continually improving its AIMS in accordance with ISO 42001:2023.

The following are the AI management objectives for the **current annual period: financial year 2026-27 (1 April 2026 – 31 March 2027)**. They take into account the results of the AI risk assessment (risks with AI Specificity `Direct` or `Indirect` in the [Risk Register](../../risks/risks_register.md): VP-RISK-013, 014 and 015) and of the AI system impact assessments, and are reviewed and updated at each management review.

| # | Objective | Target | Linked to |
|---|-----------|--------|-----------|
| AO1 | Impact-assessed AI | 100% of active AI systems in the [AI Systems Register](../../run/registers/ai_systems_register.md) have a completed, approved impact assessment | ISO 42001 A.5 |
| AO2 | No unmitigated high harms | Zero AI systems in production with a harm rated High in their impact assessment and no documented mitigation | Impact assessments |
| AO3 | Human oversight of tax data | 100% of AI-extracted invoice fields confirmed by a user before saving (no option to skip) | VP-RISK-014, INC-2026-003 |
| AO4 | Extraction quality | Field-level accuracy of at least 97% on the monthly evaluation sample of invoices | VP-RISK-014 |
| AO5 | No customer data used for model training by providers | Written no-training and retention terms in place for 100% of third-party AI suppliers | VP-RISK-013 |
| AO6 | Prompt-injection resilience | Zero successful prompt injections in the release test suite before each AI release | VP-RISK-015 |
| AO7 | Fast response to AI concerns | 100% of AI concerns reported by users acknowledged within the 1-hour incident acknowledgement interval | [Incident Management Policy](../../policies/incident_management_policy.md) |
| AO8 | Trained staff | 100% of engineers and Data & AI staff complete LLM security training each year | [Training Log](../../run/logs/training_log.md) |

---

## 3. Context of the Organisation

Vardhaka Pay develops and operates AI-powered features for small Indian businesses (MSMEs). It both **builds** AI (an in-house cash-flow forecasting model) and **buys** AI (a third-party large language model used through Amazon Bedrock to read invoices), and its engineers use an AI coding assistant. The AI systems are listed in the [AI Systems Register](../../run/registers/ai_systems_register.md):

| AI system | Built or bought | Customer-facing | Influences |
|-----------|-----------------|-----------------|------------|
| AI-001 Cash-flow Forecaster | Built in-house | Yes | Merchants' cash planning (advice only) |
| AI-002 Invoice Data Extractor | Third-party LLM | Yes | Invoice fields, including GSTIN and amounts, after user confirmation |
| AI-003 GitHub Copilot Business | Third-party tool | No | Source code, after peer review |
| AI-004 Support Reply Assistant | Prototype | Not yet | Draft replies (not in production) |

No Vardhaka Pay AI system makes credit, lending, employment or other decisions with legal effects on people.

The AIMS has been designed to reflect the Company's size, AI maturity, and operational context, balancing AI governance requirements with business agility.

---

## 4. Internal & External Issues

The following issues are considered in defining the scope and objectives of the AIMS.

### 4.1 Internal Issues

| Issue | Impact on AIMS |
|-------|----------------|
| Reliance on a third-party foundation model for AI-002 | Dependency on the provider for model behaviour, updates and data handling; the model version is pinned |
| Rapid AI technology evolution | Models, tools, and risks change faster than traditional software |
| Early-stage AI governance maturity | Policies and controls are being progressively implemented |
| Small Data & AI team inside Engineering | AI governance roles are combined; the Head of Data & AI runs the AIMS day to day |
| Customer documents contain personal and financial data | Data minimisation and redaction before AI processing are essential |

### 4.2 External Issues

| Issue | Impact on AIMS |
|-------|----------------|
| India has no AI-specific law yet; government AI governance guidance is evolving | AI is governed through ISO 42001 practices so the Company can adapt; the DPO and Head of Data & AI monitor MeitY publications |
| DPDP Act, 2023 and DPDP Rules, 2025 | Personal data in invoices sent to AI must have a lawful basis, be minimised and protected (see the [Data Protection Policy](../../policies/data_protection_policy.md)) |
| CERT-In Directions, 2022 | Attacks or malicious activity affecting AI and machine-learning systems are a reportable incident type (Annexure I, item xx) — 6-hour reporting applies |
| GST compliance of merchants | Wrong AI-extracted tax fields could cause wrong GST filings by merchants |
| Customer concerns about AI transparency and use of their data | Clear disclosure and no-training commitments are required |
| Evolving AI threat landscape | New attack vectors (prompt injection, adversarial documents) require ongoing attention |
| EU AI Act | Not applicable: Vardhaka Pay has no EU customers or operations (see the EN 18286 overlay note) |

---

## 5. Interested Parties

The following interested parties have been identified as having requirements relevant to AI management.

| Interested Party | Key Requirements |
|-----------------|-----------------|
| Merchants (customers) | Know when AI is used; accurate suggestions they can check; their documents not used to train third-party models |
| Merchants' buyers (people named on invoices) | Personal data processed only as needed and protected |
| Employees | Clear AI use policies; safe and responsible AI tools |
| Regulators (MeitY, CERT-In, Data Protection Board) | Compliance with the IT Act, DPDP Act and CERT-In Directions; reporting of attacks on AI systems |
| AI model providers (through AWS) | Clear contractual obligations on data handling and model governance |
| Partner bank and payment aggregator | Assurance that AI does not affect payment instructions |
| Investors and board | Adequate AI risk management; reputational protection |
| Future certification body | Compliance with ISO 42001:2023 requirements |

### 5.1 Contact with Authorities
The CISO and DPO maintain contacts with CERT-In, the Data Protection Board and law enforcement through the [Emergency Contacts Register](../../run/registers/emergency_contacts_register.md). These contacts are used for AI incidents in the same way as for other incidents.

### 5.2 Contact with Special Interest Groups
The Head of Data & AI follows AI security and governance sources, including the OWASP Top 10 for LLM Applications (see the [Security Feeds Register](../../run/registers/security_feeds_register.md)). Intelligence gathered through these channels feeds into the AI risk assessment process.

---

## 6. Dependencies & Interfaces

The AIMS does not operate in isolation. It interfaces with the following internal functions and external systems:

- **Legal & Compliance (DPO)**: DPDP Act compliance of AI data use, contract review for AI providers.
- **People (HR)**: AI safety training, onboarding, and disciplinary processes.
- **Engineering, Data & AI**: Implementation of AI technical controls, model deployment, evaluation and monitoring.
- **Finance & Procurement**: AI supplier assessment and contractual AI governance requirements.
- **Customer Success**: Receiving AI concerns from merchants and passing them to the incident process.
- **Executive Leadership**: Resource allocation, risk acceptance, and strategic AI direction.
- **AI Model Providers (through AWS)**: Model governance, data handling obligations, and incident coordination.
- **ISMS**: The AIMS operates alongside and interfaces with the ISMS; AI-related risks feed into the shared risk register.

---

## 7. Scope of the AIMS

### 7.1 In Scope

**AI Systems**
- AI-001 Cash-flow Forecaster (developed and trained in-house).
- AI-002 Invoice Data Extractor (third-party LLM through Amazon Bedrock).
- AI-003 GitHub Copilot Business (AI-assisted tool used by employees on Company code).
- Any AI prototype that processes Company or customer data (currently AI-004).

**People**
- All employees, contractors, and third parties involved in the development, deployment, or use of AI systems.

**Locations**
- Bengaluru head office.
- Remote workstations.
- AWS Mumbai region, where the AI systems run.

### 7.2 Out of Scope
- AI systems used solely for personal purposes by employees, not involving Company data.
- AI features inside third-party SaaS tools that are turned off for Company data (for example, Gemini in Google Workspace).

### 7.3 Justification
The AIMS covers all AI systems through which the Company could cause harm to merchants, their buyers or society, or incur regulatory, reputational, or operational risk. Features that are switched off cannot process Company data and so are excluded until they are approved.

---

## 8. Locations

The AIMS applies to the following locations:

| Location | Type | In Scope |
|----------|------|----------|
| Bengaluru head office | Primary place of business | Full scope |
| Remote working locations | Employee home offices | Logical controls only |
| AWS Mumbai (ap-south-1) | Cloud region hosting AI systems | AI system deployment and monitoring |

---

## 9. Governance

### 9.1 AIMS Owner
The **CTO** is accountable for the overall management and performance of the AIMS. The **Head of Data & AI** runs it day to day: the AI Systems Register, impact assessments, evaluations and AI supplier terms (see the [Roles and Responsibilities Policy](../../policies/roles_and_responsibilities_policy.md)).

### 9.2 CISO
The **CISO** is responsible for the security dimension of AI governance, including AI-specific incident response, adversarial testing standards, and the AI risks in the risk register.

### 9.3 Executive Responsibility
The **CEO** provides overall leadership and ensures that adequate resources are allocated to the AIMS. The CEO approves the AIMS Policy and any significant changes to the AIMS scope or risk appetite.

### 9.4 All Employees
All employees and contractors are responsible for complying with AI policies, using AI systems responsibly, and reporting AI-related concerns or incidents promptly.

Full role definitions are documented in the **[Roles and Responsibilities Policy](../../policies/roles_and_responsibilities_policy.md)**.

---

## 10. Executive Management Review

The AIMS is reviewed as part of the annual ISMS management review (see the [ISMS Policy](../../policies/isms_policy.md)), at least once every 12 months. The review covers:

- Results of internal audits and AI system assessments.
- Status of actions from previous reviews.
- Feedback from interested parties, including merchants and regulators.
- AI risk assessment results and treatment plan status.
- AI system impact assessment outcomes and open findings.
- Performance against AI management objectives (Section 2).
- AI incidents (for example, [INC-2026-003](../../run/records/inc_2026_003_invoice_extraction_errors.md)).
- Changes in internal and external context, including Indian AI governance developments.
- Opportunities for continual improvement.
- Resource adequacy.

Outputs of the management review include decisions on AIMS improvements, resource allocations, and updates to policies or objectives. Review minutes are documented and retained.

---

## 11. Activities of the AIMS

The AIMS operates through the following recurring activities:

| Activity | Frequency | Owner |
|----------|-----------|-------|
| AI risk assessment review | Annual (or after significant change) | CISO / Head of Data & AI |
| AI system impact assessment | Per AI system, before deployment and annually | Head of Data & AI |
| AI system inventory review | Annual | Head of Data & AI |
| Extraction accuracy evaluation (AI-002) | Monthly | Head of Data & AI |
| Forecast accuracy review (AI-001) | Quarterly | Head of Data & AI |
| Internal audit | Annual | ISMS Owner (see [audit_policy.md](../../policies/audit_policy.md)) |
| Management review | Annual | CEO / CTO |
| Policy and documented information review | Annual (every 12 months, or after significant change) | Policy owners / CTO |
| AI safety and LLM security training | Annual (onboarding + refresh) | CPO |
| Supplier AI assessment | Annual | COO |
| AI incident response exercises | Annual | CISO |

---

## 12. Description of Activities

### 12.1 AI Risk Assessment
Risks specific to AI systems are identified, assessed, and treated in accordance with the **[Risk Assessment Procedure](../../risks/risk_assessment_procedure.md)**. Results are documented in the **[Risk Register](../../risks/risks_register.md)**, with AI Specificity classified as `Indirect` or `Direct`. The **[AI Systems Register](../../run/registers/ai_systems_register.md)** maintains an inventory of all AI systems in scope.

### 12.2 AI System Impact Assessment
Before any AI system is deployed, an impact assessment shall be completed in accordance with the **[AI System Impact Assessment Template](../procedures/ai_system_impact_assessment_template.md)**. The assessment evaluates potential harms to individuals, groups, and society, and defines mitigation measures and human oversight requirements. Completed assessments are records in `run/records/` and are linked from the AI Systems Register.

### 12.3 Policy and Documented Information Management
**Review interval: 12 months.** All AIMS policies and documented information are reviewed at least every 12 months. Policy owners are responsible for initiating reviews and obtaining approval from the CTO (the CEO for this policy). Documented information shall remain accurate, accessible, and fit for purpose. Version history is maintained in the Changelog of each document and in git.

### 12.4 AI Safety Training
All employees complete AI safety training as part of the annual security awareness programme, as defined in the **[Employee Training Procedure](../../procedures/employee_training_procedure.md)**. Employees developing or operating AI systems receive additional LLM security training.

### 12.5 AI Incident Management
AI-specific incidents are managed in accordance with the **[Incident Response Plan](../../incidents/incident_response_plan.md)**, which has an AI playbook. AI incidents include hallucination, biased output, prompt injection, model failure, data leakage to a model provider, and harmful AI-generated content. Users report AI concerns through the route in each system's "Information for Users", and reports are acknowledged within the 1-hour interval set in the Incident Management Policy.

### 12.6 Supplier AI Management
Third-party AI providers and suppliers using AI to process Company data are assessed in accordance with the **[Supplier Security Policy](../../policies/supplier_security_policy.md)** and the **[Supplier Security Review Template](../../procedures/supplier_security_review_template.md)**.

### 12.7 Nonconformity and Corrective Actions
Nonconformities identified from any source (audits, incidents, management reviews, or employee feedback) shall be recorded, root-caused, and resolved by the responsible owner. Corrective actions are tracked in the [Actions Register](../../run/registers/actions_register.md) and reported at the next management review.

### 12.8 Performance Monitoring and Measurement
The Head of Data & AI monitors and measures AI management performance against the objectives in Section 2. Key inputs include monthly evaluation results, AI incident metrics, impact assessment outcomes, training completion rates, and audit findings. Results are consolidated and presented at the annual management review.

### 12.9 Continual Improvement
Improvement opportunities are identified from all AIMS activities, including audits, incidents, risk assessments, management reviews, and performance monitoring. They are recorded in the Actions Register, prioritised based on risk and impact, and tracked to completion.

---

## 13. Risks of the AIMS

The following risks to the effective operation of the AIMS have been identified:

| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|------------|
| Insufficient AI governance expertise in a small team | Medium | High | Role-specific LLM security training; external advice when needed |
| Model provider changes model behaviour without notice | Medium | High | Pinned model version; re-evaluation before any version change |
| Low AI safety awareness among staff | Medium | Medium | Mandatory annual AI safety training |
| Dependency on one third-party AI provider | Medium | Medium | Model-agnostic extraction interface; evaluation set allows switching models |
| Failure to keep AI policies current with Indian guidance | Medium | Medium | Annual review cycle; DPO monitors MeitY publications |

---

## 14. Opportunities of the AIMS

The following opportunities have been identified through the operation of the AIMS:

- **Customer trust**: Clear AI disclosure and no-training commitments make merchants comfortable using *Vardhaka Insights*.
- **Reduced AI incident impact**: Mature detection and response reduce the cost and reputational impact of AI incidents.
- **Regulatory readiness**: A strong AIMS prepares the Company for future Indian AI rules and for any expansion abroad.
- **Responsible innovation**: A governed AI framework enables faster, more confident AI adoption, including the support assistant prototype.
- **Supplier confidence**: Clear AI requirements strengthen the Company's position with AI suppliers.

---

## 15. Compliance
Non-compliance with this policy may result in disciplinary action, up to and including termination of employment or contracts.

## 16. Review and Updates
This policy will be reviewed every 12 months or following significant changes to the organisation, its AI systems, or the regulatory landscape.

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | CTO | CEO | Initial version |
| 1.1 | 2026-11-27 | CTO | CEO | Organisation name changed from the template placeholder to Vardhaka Pay; full adaptation for Vardhaka Pay is planned in Phase 9 |
| 1.2 | 2026-11-27 | CTO | CEO | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): measurable FY 2026-27 AI objectives linked to AI risks and impact assessments, the four AI systems, Indian context (DPDP Act, CERT-In Annexure I item xx, no AI-specific law yet) replacing the EU AI Act and EU authorities, Head of Data & AI role, explicit 12-month review interval, AI reporting route |
