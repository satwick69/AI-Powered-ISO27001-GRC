# Risk Assessment Policy

## 1. Purpose
This policy establishes a framework for identifying, evaluating, and treating risks to the confidentiality, integrity, and availability of the information handled by Vardhaka Pay Technologies Private Limited ("the Company"), in alignment with **ISO 27001:2022 (Clause 6.1 — Actions to address risks and opportunities, Clauses 8.2 and 8.3, and Control A.5.7 — Threat intelligence)**.

## 2. Scope
This policy applies to all employees, contractors, and third-party suppliers with access to the Company's information systems, data, or infrastructure, and to all products, systems and processes within the scope defined in the [ISMS Policy](isms_policy.md), including AI systems.

## 3. Risk Appetite
Risk appetite is the amount of risk the Company is willing to accept in pursuit of its objectives. It is set by the CEO and reviewed at each management review.

| Risk category | Appetite | What it means in practice |
|---------------|----------|---------------------------|
| Customer and personal data (confidentiality) | **Very low** | Medium and High risks must be treated; only Low risks may be accepted |
| Payment integrity (wrong or diverted payouts, tampered payment instructions) | **Very low** | Medium and High risks must be treated; only Low risks may be accepted |
| Regulatory and contractual compliance (DPDP Act, CERT-In Directions, partner bank contracts) | **Very low** | Medium and High risks must be treated; only Low risks may be accepted |
| AI output quality and responsible AI | **Low** | High risks must be treated; Medium risks need human oversight before they may be accepted |
| Availability of payment features (*Vardhaka Collect*) | **Low** | High risks must be treated; Medium risks may be accepted by the CTO with justification |
| Availability of non-payment features (*Invoice*, *Insights*) | **Moderate** | Medium risks may be accepted by the risk owner with justification |
| Office and facilities | **Moderate** | Medium risks may be accepted by the COO with justification |

High risks may only be accepted by the **CEO**, in writing, with a review date. The acceptance rules are applied through the thresholds in the [Risk Assessment Procedure](../risks/risk_assessment_procedure.md).

## 4. Risk Assessment Process
Risk assessments shall be conducted using the methodology defined in the [Risk Assessment Procedure](../risks/risk_assessment_procedure.md). Results are recorded in the [Risk Register](../risks/risks_register.md), and treatment work is tracked in the [Actions Register](../run/registers/actions_register.md).

## 5. Roles and Responsibilities
The ISMS Owner is accountable for the risk process, the CISO runs it, and each risk has a named owner. Full roles are defined in the [Risk Assessment Procedure](../risks/risk_assessment_procedure.md) and the [Roles and Responsibilities Policy](roles_and_responsibilities_policy.md).

## 6. Risk Assessment and Register Review Frequency
**Review frequency: every 12 months.** A full risk assessment shall be conducted, and the risk register reviewed and updated, at least annually (every 12 months), and additionally:
- after any significant change to the business, products, technology or suppliers (for example, adding a new AI model or a new payment partner);
- after any high-severity security incident or personal data breach;
- when threat intelligence (see the [Threat Intelligence Log](../run/logs/threat_intel_log.md)) shows a new or increased threat.

High risks are reviewed by the Information Security Steering Committee every quarter.

## 7. Threat Intelligence
The CISO collects threat intelligence from the sources in the [Security Feeds Register](../run/registers/security_feeds_register.md), including CERT-In advisories. Relevant items are recorded in the Threat Intelligence Log and assessed for their effect on existing risks.

## 8. Compliance
Non-compliance with this policy may result in disciplinary action, up to and including termination of employment or contracts.

## 9. Review and Updates
This policy will be reviewed every 12 months or after significant changes to the business or threat landscape.


---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | ISMS Owner | ISMS Owner | Initial version |
| 1.1 | 2026-11-27 | ISMS Owner | CEO | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): risk appetite by category, CEO-only acceptance of High risks, review triggers, quarterly Steering Committee review, threat intelligence sources |
