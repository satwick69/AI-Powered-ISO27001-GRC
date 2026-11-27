# Human Resource Security Policy

## 1. Purpose
This policy ensures the protection of information assets throughout the employee lifecycle at Vardhaka Pay in alignment with **ISO 27001:2022 (Controls A.6.1 – A.6.6 and A.6.8)**, which cover screening, terms of employment, security training, disciplinary process, responsibilities upon termination, confidentiality agreements and event reporting.

## 2. Scope
This policy applies to all employees, interns, contractors, and third parties with access to the Company's information systems or data.

## 3. Policy Statements
### 3.1 Pre-Employment
- Background verification shall be completed for all new hires **before** they get access to customer data, through an approved verification supplier and **with the candidate's consent**. It covers identity, education, previous employment and, for roles with access to payout data or production systems, criminal record and credit checks where lawful.
- The depth of verification is proportionate to the role's access (for example, Security, IT, Engineering with production access and Customer Success are checked in full).
- Employment contracts shall include confidentiality and information security clauses, and every new joiner signs the [Confidentiality Agreement](../procedures/confidentiality_agreement_template.md) before access is granted.

### 3.2 During Employment
- Employees shall complete information security training within 30 days of joining and every year.
- Access rights shall be reviewed quarterly and revoked when no longer needed (see the [Access Control Policy](access_control_policy.md)).
- Employees shall report security events, suspected phishing, fraud attempts or vulnerabilities immediately in Slack `#security` or to the security on-call (A.6.8).
- When an employee changes role, access for the old role is removed within 5 working days.

### 3.3 Disciplinary Process
- Breaches of security policies are handled through the Company's formal disciplinary process, run by the CPO with the employee's manager and the CISO.
- The response is proportionate to the seriousness of the breach and whether it was intentional, and the employee has the right to respond before a decision. Good-faith reporting of mistakes is not punished (see the [Incident Management Policy](incident_management_policy.md)).

### 3.4 Termination or Change of Employment
- Access rights shall be revoked on the last working day (immediately on dismissal), as defined in the [Onboarding and Offboarding Procedure](../procedures/onboarding_offboarding_procedure.md).
- Company assets (laptop, security key, badge) shall be returned.
- Leavers are reminded in writing of their ongoing confidentiality obligations, which continue after employment ends.

### 3.5 Training and Awareness
- All employees and contractors shall complete information security awareness training upon onboarding (within 30 days) and at least annually thereafter.
- Training covers key topics including data protection under the DPDP Act, acceptable use, phishing and payment fraud awareness, incident reporting, and password and MFA security.
- Role-specific training shall be provided where relevant — developers receive secure coding training (including AI and LLM security), Customer Success receives training on social engineering and payout account changes, IT and security staff receive security operations training, and managers receive training on their security responsibilities.
- Completion of training is tracked by the CPO and reported at the annual management review.
- Employees who fail to complete mandatory training within the required timeframe will be followed up by their manager and the CPO, and their access may be suspended.
- Employees who use AI systems shall additionally receive training on safe AI use, including avoiding sensitive data in prompts and critically evaluating AI-generated outputs.
- The detailed training programme is defined in the **[Employee Training Procedure](../procedures/employee_training_procedure.md)**.

## 4. Operational Procedure
The operational steps for onboarding and offboarding — including checklists for access provisioning, device setup, training, asset return, and access revocation — are defined in the **[Onboarding and Offboarding Procedure](../procedures/onboarding_offboarding_procedure.md)**.

## 5. Compliance
Non-compliance with this policy may result in disciplinary action, up to and including termination of employment or contracts.


---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | Chief People Officer (CPO) | ISMS Owner | Initial version |
| 1.1 | 2026-11-27 | Chief People Officer (CPO) | ISMS Owner | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): consent-based, role-proportionate background verification, NDA before access, role change rule, formal disciplinary process (A.6.4), event reporting channel (A.6.8), 30-day training deadline, role-specific training for Customer Success and AI security |
