# Statement of Applicability — ISO 42001:2023 (SoA)

## 1. Introduction
This **Statement of Applicability (SoA)** identifies the controls from **Annex A of ISO 42001:2023** that are applicable to the organization and justifies their inclusion or exclusion. It also tracks the implementation status and the document(s) that implement each control. This document is a key artefact of the **AI Management System (AIMS)**.

The **Inclusion / exclusion justification** and **Implementation status** columns use the values defined in the [ISO 27001 Statement of Applicability](../statement_of_applicability.md).

---

> **Fictional organisation.** Vardhaka Pay's ISO 42001 gap assessment as of 27 November 2026. Vardhaka Pay is fictional and is **not ISO 42001 certified**. "Risk" justifications are derived from `42001:`-prefixed controls in the [Risk Register](../risks/risks_register.md); every partial status names its closing action.

## 2. Scope
This SoA applies to all AI systems developed, deployed, or used within the scope of the AIMS, including:
- AI models developed internally.
- Third-party AI services and APIs integrated into Company products or operations.
- AI-assisted tools used by employees to process Company data.

---

## 3. ISO 42001:2023 Clause Requirements

The following table tracks implementation of the mandatory ISO 42001:2023 clauses (4–10).

| Clause | Requirement | Description | Implementation status | Document |
|--------|-------------|-------------|--------|----------|
| 4.1 | Understanding the organization and its context | Identify internal and external factors relevant to AI system development and use. | ✅ Implemented | [aims_policy.md](policies/aims_policy.md) |
| 4.2 | Understanding the needs and expectations of interested parties | Determine stakeholder requirements and expectations for AI systems. | ✅ Implemented | [aims_policy.md](policies/aims_policy.md) |
| 4.3 | Determining the scope of the AI management system | Define boundaries and applicability of the AI management system. | ✅ Implemented | [aims_policy.md](policies/aims_policy.md) |
| 4.4 | AI management system | Establish, implement, maintain and improve the AI management system. | ✅ Implemented | [aims_policy.md](policies/aims_policy.md) |
| 5.1 | Leadership and commitment | Demonstrate commitment to AI governance through active leadership involvement. | ✅ Implemented | [aims_policy.md](policies/aims_policy.md) |
| 5.2 | AI policy | Establish an AI policy appropriate to organizational purpose and objectives. | ✅ Implemented | [aims_policy.md](policies/aims_policy.md) |
| 5.3 | Roles, responsibilities and authorities | Assign and communicate AI-related roles, responsibilities and authorities. | ✅ Implemented | [aims_policy.md](policies/aims_policy.md), [roles_and_responsibilities_policy.md](../policies/roles_and_responsibilities_policy.md) |
| 6.1.1 | Actions to address risks and opportunities — General | — | ✅ Implemented | [risk_assessment_procedure.md](../risks/risk_assessment_procedure.md) |
| 6.1.2 | AI risk assessment | — | ✅ Implemented | [risk_assessment_procedure.md](../risks/risk_assessment_procedure.md), [risks_register.md](../risks/risks_register.md) |
| 6.1.3 | AI risk treatment | — | ⚠️ Partially implemented — ACT-013, ACT-014, ACT-015 | [risk_assessment_procedure.md](../risks/risk_assessment_procedure.md), [risks_register.md](../risks/risks_register.md), [actions_register.md](../run/registers/actions_register.md) |
| 6.1.4 | AI system impact assessment | — | ✅ Implemented | [ai_system_impact_assessment_template.md](procedures/ai_system_impact_assessment_template.md), [ai_systems_register.md](../run/registers/ai_systems_register.md) |
| 6.2 | AI objectives and planning to achieve them | Establish measurable AI objectives and plans to achieve them. | ✅ Implemented | [aims_policy.md](policies/aims_policy.md) |
| 6.3 | Planning of changes | Plan and manage changes to the AI management system. | ✅ Implemented | [change_management_policy.md](../policies/change_management_policy.md) |
| 7.1 | Resources | Determine and provide resources needed for AI management. | ✅ Implemented | [aims_policy.md](policies/aims_policy.md) |
| 7.2 | Competence | Ensure personnel have necessary competence for AI-related activities. | ✅ Implemented | [employee_training_procedure.md](../procedures/employee_training_procedure.md) |
| 7.3 | Awareness | Ensure awareness of AI policy, roles and system implications. | ✅ Implemented | [employee_training_procedure.md](../procedures/employee_training_procedure.md) |
| 7.4 | Communication | Determine internal and external communication requirements for AI. | ✅ Implemented | [aims_policy.md](policies/aims_policy.md), [ai_end_user_acceptable_use_policy.md](policies/ai_end_user_acceptable_use_policy.md) |
| 7.5.1 | Documented information — General | Include required documented information in the AI management system. | ✅ Implemented | [aims_policy.md](policies/aims_policy.md) |
| 7.5.2 | Creating and updating documented information | Ensure proper identification, format and review of documentation. | ✅ Implemented | [aims_policy.md](policies/aims_policy.md) |
| 7.5.3 | Control of documented information | Control availability, distribution and protection of documentation. | ✅ Implemented | [aims_policy.md](policies/aims_policy.md) |
| 8.1 | Operational planning and control | Plan, implement and control processes for AI system operations. | ✅ Implemented | [aims_policy.md](policies/aims_policy.md), [secure_ai_development_policy.md](policies/secure_ai_development_policy.md) |
| 8.2 | AI risk assessment | Conduct risk assessments for AI systems considering impacts and likelihood. | ✅ Implemented | [risk_assessment_procedure.md](../risks/risk_assessment_procedure.md), [risks_register.md](../risks/risks_register.md) |
| 8.3 | AI risk treatment | Select and implement appropriate AI risk treatment options. | ⚠️ Partially implemented — ACT-013, ACT-014, ACT-015 | [risk_assessment_procedure.md](../risks/risk_assessment_procedure.md), [risks_register.md](../risks/risks_register.md) |
| 8.4 | AI system impact assessment | Assess potential impacts of AI systems on individuals and society. | ✅ Implemented | [ai_system_impact_assessment_template.md](procedures/ai_system_impact_assessment_template.md), [ai_impact_assessment_ai_001_cashflow_forecaster.md](../run/records/ai_impact_assessment_ai_001_cashflow_forecaster.md), [ai_impact_assessment_ai_002_invoice_extractor.md](../run/records/ai_impact_assessment_ai_002_invoice_extractor.md), [ai_impact_assessment_ai_003_copilot.md](../run/records/ai_impact_assessment_ai_003_copilot.md) |
| 9.1 | Monitoring, measurement, analysis and evaluation | Monitor, measure, analyze and evaluate AI system performance. | ✅ Implemented | [aims_policy.md](policies/aims_policy.md), [audit_policy.md](../policies/audit_policy.md) |
| 9.2.1 | Internal audit — General | Conduct internal audits at planned intervals. | ✅ Implemented | [audit_policy.md](../policies/audit_policy.md), [internal_audit_2026_10.md](../run/records/internal_audit_2026_10.md) |
| 9.2.2 | Internal audit programme | Plan, establish and maintain an internal audit programme. | ✅ Implemented | [audit_policy.md](../policies/audit_policy.md) |
| 9.3.1 | Management review — General | Review the AI management system at planned intervals. | ✅ Implemented | [management_review_template.md](../procedures/management_review_template.md), [management_review_2026_05.md](../run/records/management_review_2026_05.md) |
| 9.3.2 | Management review inputs | Include specified inputs in management reviews. | ✅ Implemented | [management_review_template.md](../procedures/management_review_template.md) |
| 9.3.3 | Management review results | Document decisions and actions from management reviews. | ✅ Implemented | [management_review_template.md](../procedures/management_review_template.md), [actions_register.md](../run/registers/actions_register.md) |
| 10.1 | Continual improvement | Continually improve suitability, adequacy and effectiveness of AI management. | ✅ Implemented | [aims_policy.md](policies/aims_policy.md), [actions_register.md](../run/registers/actions_register.md) |
| 10.2 | Nonconformity and corrective action | React to nonconformities and take corrective action. | ✅ Implemented | [actions_register.md](../run/registers/actions_register.md), [audit_policy.md](../policies/audit_policy.md) |

---

## 4. Annex A Controls

### A.2 Policies related to AI

| Control | Title | Description | Inclusion / exclusion justification | Implementation status | Document |
|---------|-------|-------------|--------|--------|----------|
| A.2.2 | AI policy | Define and communicate the organization's AI policy. | Baseline | ✅ Implemented | [aims_policy.md](policies/aims_policy.md) |
| A.2.3 | Alignment with other organizational policies | Ensure AI policy aligns with other organizational policies. | Baseline | ✅ Implemented | [aims_policy.md](policies/aims_policy.md) |
| A.2.4 | Review of the AI policy | Review AI policy at defined intervals or upon significant changes. | Baseline | ✅ Implemented | [aims_policy.md](policies/aims_policy.md) |

### A.3 Internal organization

| Control | Title | Description | Inclusion / exclusion justification | Implementation status | Document |
|---------|-------|-------------|--------|--------|----------|
| A.3.2 | AI roles and responsibilities | Define roles and responsibilities for AI system activities. | Baseline | ✅ Implemented | [aims_policy.md](policies/aims_policy.md), [roles_and_responsibilities_policy.md](../policies/roles_and_responsibilities_policy.md) |
| A.3.3 | Reporting of concerns | Establish processes for reporting AI-related concerns. | Baseline | ✅ Implemented | [aims_policy.md](policies/aims_policy.md), [ai_end_user_acceptable_use_policy.md](policies/ai_end_user_acceptable_use_policy.md), [incident_management_policy.md](../policies/incident_management_policy.md) |

### A.4 Resources for AI systems

| Control | Title | Description | Inclusion / exclusion justification | Implementation status | Document |
|---------|-------|-------------|--------|--------|----------|
| A.4.2 | Resource documentation | Document resources required for AI system development and operation. | Baseline | ✅ Implemented | [ai_systems_register.md](../run/registers/ai_systems_register.md), [assets_register.md](../run/registers/assets_register.md) |
| A.4.3 | Data resources | Manage data resources used in AI systems. | Baseline, Legal | ✅ Implemented | [ai_impact_assessment_ai_001_cashflow_forecaster.md](../run/records/ai_impact_assessment_ai_001_cashflow_forecaster.md), [ai_impact_assessment_ai_002_invoice_extractor.md](../run/records/ai_impact_assessment_ai_002_invoice_extractor.md) |
| A.4.4 | Tooling resources | Manage tools used for AI system development and operation. | Baseline | ✅ Implemented | [secure_ai_development_policy.md](policies/secure_ai_development_policy.md), [assets_register.md](../run/registers/assets_register.md) |
| A.4.5 | System and computing resources | Manage computing infrastructure for AI systems. | Baseline | ✅ Implemented | [assets_register.md](../run/registers/assets_register.md), [operations_security_policy.md](../policies/operations_security_policy.md) |
| A.4.6 | Human resources | Manage human resources involved in AI activities. | Baseline | ✅ Implemented | [roles_and_responsibilities_policy.md](../policies/roles_and_responsibilities_policy.md), [employee_training_procedure.md](../procedures/employee_training_procedure.md) |

### A.5 Assessing impacts of AI systems

| Control | Title | Description | Inclusion / exclusion justification | Implementation status | Document |
|---------|-------|-------------|--------|--------|----------|
| A.5.2 | AI system impact assessment process | Establish processes for assessing AI system impacts. | Baseline | ✅ Implemented | [ai_system_impact_assessment_template.md](procedures/ai_system_impact_assessment_template.md), [aims_policy.md](policies/aims_policy.md) |
| A.5.3 | Documentation of AI system impact assessments | Document AI system impact assessments. | Baseline | ✅ Implemented | [ai_systems_register.md](../run/registers/ai_systems_register.md), [ai_impact_assessment_ai_001_cashflow_forecaster.md](../run/records/ai_impact_assessment_ai_001_cashflow_forecaster.md), [ai_impact_assessment_ai_002_invoice_extractor.md](../run/records/ai_impact_assessment_ai_002_invoice_extractor.md), [ai_impact_assessment_ai_003_copilot.md](../run/records/ai_impact_assessment_ai_003_copilot.md) |
| A.5.4 | Assessing AI system impact on individuals or groups of individuals | Assess impacts on individuals or groups of individuals affected by AI systems. | Baseline, Legal | ✅ Implemented | [ai_impact_assessment_ai_001_cashflow_forecaster.md](../run/records/ai_impact_assessment_ai_001_cashflow_forecaster.md), [ai_impact_assessment_ai_002_invoice_extractor.md](../run/records/ai_impact_assessment_ai_002_invoice_extractor.md), [ai_impact_assessment_ai_003_copilot.md](../run/records/ai_impact_assessment_ai_003_copilot.md) |
| A.5.5 | Assessing societal impacts of AI systems | Assess broader societal impacts of AI systems. | Baseline | ✅ Implemented | [ai_impact_assessment_ai_001_cashflow_forecaster.md](../run/records/ai_impact_assessment_ai_001_cashflow_forecaster.md), [ai_impact_assessment_ai_002_invoice_extractor.md](../run/records/ai_impact_assessment_ai_002_invoice_extractor.md), [ai_impact_assessment_ai_003_copilot.md](../run/records/ai_impact_assessment_ai_003_copilot.md) |

### A.6 AI system life cycle

| Control | Title | Description | Inclusion / exclusion justification | Implementation status | Document |
|---------|-------|-------------|--------|--------|----------|
| A.6.1.2 | Objectives for responsible development of AI system | Define objectives for responsible AI system development. | Baseline | ✅ Implemented | [aims_policy.md](policies/aims_policy.md), [secure_ai_development_policy.md](policies/secure_ai_development_policy.md) |
| A.6.1.3 | Processes for responsible AI system design and development | Establish processes for responsible AI design and development. | Baseline | ✅ Implemented | [secure_ai_development_policy.md](policies/secure_ai_development_policy.md), [change_management_policy.md](../policies/change_management_policy.md) |
| A.6.2.2 | AI system requirements and specification | Define and document AI system requirements and specifications. | Baseline | ✅ Implemented | [secure_ai_development_policy.md](policies/secure_ai_development_policy.md), [ai_impact_assessment_ai_002_invoice_extractor.md](../run/records/ai_impact_assessment_ai_002_invoice_extractor.md) |
| A.6.2.3 | Documentation of AI system design and development | Document AI system design and development activities. | Baseline | ✅ Implemented | [secure_ai_development_policy.md](policies/secure_ai_development_policy.md), [ai_system_technical_documentation_template.md](procedures/ai_system_technical_documentation_template.md) |
| A.6.2.4 | AI system verification and validation | Verify and validate AI systems against requirements. | Risk, Baseline | ⚠️ Partially implemented — ACT-014, ACT-015 | [secure_ai_development_policy.md](policies/secure_ai_development_policy.md), [ai_impact_assessment_ai_002_invoice_extractor.md](../run/records/ai_impact_assessment_ai_002_invoice_extractor.md) |
| A.6.2.5 | AI system deployment | Control deployment of AI systems into production. | Baseline | ✅ Implemented | [secure_ai_development_policy.md](policies/secure_ai_development_policy.md), [change_management_policy.md](../policies/change_management_policy.md) |
| A.6.2.6 | AI system operation and monitoring | Monitor AI system operation and performance. | Risk, Baseline | ⚠️ Partially implemented — ACT-014 | [secure_ai_development_policy.md](policies/secure_ai_development_policy.md), [ai_impact_assessment_ai_002_invoice_extractor.md](../run/records/ai_impact_assessment_ai_002_invoice_extractor.md) |
| A.6.2.7 | AI system technical documentation | Maintain technical documentation for AI systems. | Baseline | ⚠️ Partially implemented — ACT-028 | [ai_system_technical_documentation_template.md](procedures/ai_system_technical_documentation_template.md) |
| A.6.2.8 | AI system recording of event logs | Record event logs for AI system activities. | Baseline, Legal | ✅ Implemented | [secure_ai_development_policy.md](policies/secure_ai_development_policy.md), [data_retention_disposal_policy.md](../policies/data_retention_disposal_policy.md) |

### A.7 Data for AI systems

| Control | Title | Description | Inclusion / exclusion justification | Implementation status | Document |
|---------|-------|-------------|--------|--------|----------|
| A.7.2 | Data for development and enhancement of AI system | Manage data used for AI system development and enhancement. | Baseline, Legal | ✅ Implemented | [secure_ai_development_policy.md](policies/secure_ai_development_policy.md), [ai_impact_assessment_ai_001_cashflow_forecaster.md](../run/records/ai_impact_assessment_ai_001_cashflow_forecaster.md) |
| A.7.3 | Acquisition of data | Control acquisition of data for AI systems. | Legal | ✅ Implemented | [secure_ai_development_policy.md](policies/secure_ai_development_policy.md), [data_protection_policy.md](../policies/data_protection_policy.md) |
| A.7.4 | Quality of data for AI systems | Ensure data quality meets AI system requirements. | Risk, Baseline | ⚠️ Partially implemented — ACT-013 | [secure_ai_development_policy.md](policies/secure_ai_development_policy.md), [ai_impact_assessment_ai_002_invoice_extractor.md](../run/records/ai_impact_assessment_ai_002_invoice_extractor.md) |
| A.7.5 | Data provenance | Track and document data origin and lineage. | Baseline | ✅ Implemented | [secure_ai_development_policy.md](policies/secure_ai_development_policy.md) |
| A.7.6 | Data preparation | Control data preparation processes for AI systems. | Baseline | ✅ Implemented | [secure_ai_development_policy.md](policies/secure_ai_development_policy.md) |

### A.8 Information for interested parties of AI systems

| Control | Title | Description | Inclusion / exclusion justification | Implementation status | Document |
|---------|-------|-------------|--------|--------|----------|
| A.8.2 | System documentation and information for users | Provide system documentation and user information. | Baseline | ✅ Implemented | [ai_end_user_acceptable_use_policy.md](policies/ai_end_user_acceptable_use_policy.md), [ai_impact_assessment_ai_001_cashflow_forecaster.md](../run/records/ai_impact_assessment_ai_001_cashflow_forecaster.md), [ai_impact_assessment_ai_002_invoice_extractor.md](../run/records/ai_impact_assessment_ai_002_invoice_extractor.md) |
| A.8.3 | External reporting | Enable relevant parties to report negative effects. | Baseline | ✅ Implemented | [ai_impact_assessment_ai_001_cashflow_forecaster.md](../run/records/ai_impact_assessment_ai_001_cashflow_forecaster.md), [ai_impact_assessment_ai_002_invoice_extractor.md](../run/records/ai_impact_assessment_ai_002_invoice_extractor.md), [incident_management_policy.md](../policies/incident_management_policy.md) |
| A.8.4 | Communication of incidents | Communicate AI-related incidents to relevant parties. | Legal | ✅ Implemented | [incident_management_policy.md](../policies/incident_management_policy.md), [incident_response_plan.md](../incidents/incident_response_plan.md) |
| A.8.5 | Information for interested parties | Provide information to interested parties about AI systems. | Baseline | ✅ Implemented | [aims_policy.md](policies/aims_policy.md), [ai_end_user_acceptable_use_policy.md](policies/ai_end_user_acceptable_use_policy.md) |

### A.9 Use of AI systems

| Control | Title | Description | Inclusion / exclusion justification | Implementation status | Document |
|---------|-------|-------------|--------|--------|----------|
| A.9.2 | Processes for responsible use of AI systems | Establish processes for responsible AI system use. | Risk, Baseline | ⚠️ Partially implemented — ACT-014 | [ai_end_user_acceptable_use_policy.md](policies/ai_end_user_acceptable_use_policy.md), [ai_impact_assessment_ai_002_invoice_extractor.md](../run/records/ai_impact_assessment_ai_002_invoice_extractor.md) |
| A.9.3 | Objectives for responsible use of AI system | Define objectives for responsible use of AI systems. | Baseline | ✅ Implemented | [aims_policy.md](policies/aims_policy.md) |
| A.9.4 | Intended use of the AI system | Document and communicate intended use of AI systems. | Baseline | ✅ Implemented | [ai_systems_register.md](../run/registers/ai_systems_register.md), [ai_end_user_acceptable_use_policy.md](policies/ai_end_user_acceptable_use_policy.md) |

### A.10 Third-party and customer relationships

| Control | Title | Description | Inclusion / exclusion justification | Implementation status | Document |
|---------|-------|-------------|--------|--------|----------|
| A.10.2 | Allocating responsibilities | Allocate AI-related responsibilities between parties. | Baseline | ✅ Implemented | [aims_policy.md](policies/aims_policy.md), [roles_and_responsibilities_policy.md](../policies/roles_and_responsibilities_policy.md) |
| A.10.3 | Suppliers | Manage suppliers involved in AI system activities. | Risk, Contractual | ⚠️ Partially implemented — ACT-013 | [supplier_security_policy.md](../policies/supplier_security_policy.md), [supplier_security_review_template.md](../procedures/supplier_security_review_template.md), [supplier_review_sup001_aws_2026_06.md](../run/records/supplier_review_sup001_aws_2026_06.md) |
| A.10.4 | Customers | Manage customer relationships for AI systems. | Contractual, Legal | ✅ Implemented | [ai_end_user_acceptable_use_policy.md](policies/ai_end_user_acceptable_use_policy.md), [data_protection_policy.md](../policies/data_protection_policy.md) |

---

## 5. Review and Updates
This SoA will be reviewed **annually** or after significant changes to the AIMS, AI systems in scope, or applicable regulations (e.g., EU AI Act).

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | CTO | CEO | Initial version |
| 1.1 | 2026-11-27 | CTO | CEO | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): all clauses and 38 Annex A controls assessed — justification (Risk derived from the risk register), status with closing actions, and links to the impact assessments, supplier review, audit and management review records |
