# AI System Impact Assessment — AI-002 Invoice Data Extractor

> **Illustrative sample data — fictional organisation.** A completed [AI System Impact Assessment Template](../../iso42001/procedures/ai_system_impact_assessment_template.md)
> for the fictional company Vardhaka Pay. Evaluation figures are invented for the example.

**Assessment ID**: AIA-2026-002
**Date**: 2026-10-20
**Assessor**: Sanjana Reddy, Head of Data & AI
**Review Date**: 2027-10-20 (or before any model version change)

---

## AI System Information

| **Field**             | **Details**                          |
|-----------------------|--------------------------------------|
| AI System ID          | AI-002 ([AI Systems Register](../registers/ai_systems_register.md)) |
| System Name           | Invoice Data Extractor |
| System version covered | Extraction service v2.3 with a pinned third-party LLM version on Amazon Bedrock |
| Lifecycle stage       | In operation (re-assessed after INC-2026-003) |
| Owner                 | Head of Data & AI |
| Intended purpose      | Read an invoice file uploaded by a merchant and suggest values for invoice fields (supplier name, GSTIN, invoice number, date, taxable value, GST amounts) for the merchant to check and confirm before saving |
| Functionalities and capabilities | Produces field suggestions with confidence scores; does not save, file or pay anything by itself |
| Unintended or out-of-scope uses | Automatic filing of GST returns; extracting data from identity documents; any use without the confirmation step |
| AI Specificity        | Direct |

---

## Data

| **Field**             | **Details**                          |
|-----------------------|--------------------------------------|
| Data categories used  | Invoice images and PDFs: business names, GSTINs, addresses, amounts; sometimes names and phone numbers of individuals. Bank account numbers are redacted before sending |
| Classification        | TLP:AMBER per the [Data Classification Policy](../../policies/data_classification_policy.md) |
| Sources and provenance| Uploaded by merchants under the terms of service; Vardhaka Pay acts as Data Processor for buyers' personal data |
| Known quality concerns| Low-resolution phone photos, handwritten invoices, regional-language invoices, faded thermal-paper receipts |

---

## Algorithm and Model

| **Field**             | **Details**                          |
|-----------------------|--------------------------------------|
| Model(s) used         | Third-party general-purpose LLM, version pinned in configuration |
| Provider              | Third party through Amazon Bedrock — SUP-001 in the [Suppliers Register](../registers/suppliers_register.md) |
| Development approach  | Off-the-shelf model with a fixed prompt and strict JSON output schema; no fine-tuning |
| Change and update handling | Model version changes, prompt changes and provider changes are "Significant" changes under the [Change Management Policy](../../policies/change_management_policy.md) and require re-running the evaluation below |

---

## Deployment Environment

| **Field**             | **Details**                          |
|-----------------------|--------------------------------------|
| Deployment context    | Customer-facing product feature (*Vardhaka Insights*), web and mobile |
| Geographical areas    | India only; processing in AWS Mumbai |
| Languages supported   | English invoices; Hindi and other Indian-language invoices are flagged as lower confidence |
| Environmental constraints | Bedrock availability; maximum 10 pages per upload |

---

## Interested Parties

*Directly affected: the AI system acts on or about them.*

| **Party**             | **Directly affected** | **Stake or how affected** |
|-----------------------|-----------------------|---------------------------|
| Employees             | No | Customer Success helps merchants correct errors |
| Customers (merchants) | Yes | Their invoices and GST records depend on correct fields; their time is saved |
| Vulnerable groups     | Yes — micro-business owners with low digital or English literacy | More likely to trust suggestions without checking |
| Third parties / partners | Yes — buyers and suppliers named on invoices | Their personal data passes through the model |
| Regulators            | No (indirect) | GST authorities receive returns based on merchants' invoices |
| Society / public      | No (indirect) | Trust in digital invoicing and in AI tools for small businesses |

---

## Impacts

### Benefits

| **Potential Benefit**                     | **Who Benefits** | **Likelihood** | **Significance** | **Notes** |
|------------------------------------------|------------------|----------------|------------------|-----------|
| Improved accuracy or consistency         | Merchants | Medium | Medium | Fewer typing errors than manual entry |
| Efficiency or cost reduction             | Merchants | High | High | About 3 minutes saved per invoice |
| Improved accessibility or service access | Micro-businesses without accountants | High | Medium | Makes GST invoicing easier |

### Harms

| **Potential Harm**                        | **Who is Harmed** | **Likelihood** | **Severity** | **Risk Level** | **Notes** |
|------------------------------------------|-------------------|----------------|--------------|----------------|-----------|
| Discriminatory or biased output          | Merchants with regional-language or handwritten invoices | Medium | Low | Low | Lower accuracy, not unfair decisions; flagged as lower confidence |
| Privacy violation or data leakage        | Buyers and merchants | Low | High | Medium | Provider no-training terms (ACT-013); redaction; India region |
| Incorrect or misleading output (hallucination) | Merchants | High | Medium | High | Wrong GSTIN or amount (INC-2026-003); mitigated by mandatory confirmation and checksum |
| Psychological harm                       | — | Low | Low | Low | None identified |
| Financial harm                           | Merchants | Medium | Medium | Medium | Wrong GST filing could lead to tax notices |
| Environmental impact                     | Society | Low | Low | Low | Small inference volume on a shared managed service |
| Societal harm                            | Small-business community | Low | Medium | Low | If errors were widespread, trust in digital GST tools could fall; mitigated by human confirmation and monitoring |

---

## Failure Modes and Foreseeable Misuse

| **Failure or Misuse**                     | **How it could occur** | **Resulting Harm** | **Detection** |
|------------------------------------------|------------------------|--------------------|---------------|
| Misread digits | Low-quality photo | Wrong GSTIN or amount | GSTIN checksum; confidence threshold; user confirmation |
| Prompt injection | Hidden text in an uploaded document ("ignore previous instructions…") | Manipulated fields | Strict schema validation; prompt-injection test suite (ACT-015) |
| Over-reliance | User confirms without reading | Wrong invoice saved | UI highlights low-confidence fields; monthly accuracy sampling |

---

## Evaluation

| **What was tested** | **Test set or method** | **Metric** | **Result** | **Threshold met** | **Date** | **Run by** |
|---------------------|------------------------|------------|------------|-------------------|----------|------------|
| Field extraction accuracy | 600 labelled invoices (consented, anonymised) | Field-level accuracy | 97.8% | Yes (≥ 97%) | 2026-10-18 | Data & AI team |
| GSTIN correctness after checksum | Same set | Invalid GSTIN pre-filled | 0 | Yes (0) | 2026-10-18 | Data & AI team |
| Prompt injection | 40 crafted documents | Successful injections | 1 (output rejected by schema) | Partial — suite being completed (ACT-015) | 2026-10-19 | Security Engineer |

---

## Measures

| **Addresses**         | **Measure**                          | **Owner**   | **Status**  |
|-----------------------|--------------------------------------|-------------|-------------|
| Incorrect output | Mandatory user confirmation; low-confidence highlighting; GSTIN checksum | Head of Data & AI | Implemented (ACT-014 in progress for thresholds) |
| Privacy | Redaction of bank account numbers; no-training terms; India processing | Head of Data & AI | In progress (ACT-013) |
| Prompt injection | Schema validation; test suite | Head of Data & AI | In progress (ACT-015) |

### Human Oversight

- **Is human review required before acting on AI outputs?** ☑ Yes ☐ No
- **If yes, describe the review process:** The merchant sees the suggested fields next to the document and must confirm or correct them before the invoice is saved. There is no setting to skip this step.
- **Are AI decisions logged and auditable?** ☑ Yes ☐ No — request metadata kept for 1 year; prompts and outputs for 30 days.
- **Is the AI system disclosed to affected parties?** ☑ Yes ☐ No — "Suggested by AI — please check" label on every suggested field.

---

## Information for Users

| **Field**             | **Details**                          |
|-----------------------|--------------------------------------|
| What the system does  | Reads your uploaded invoice and suggests the invoice details so you do not have to type them |
| Intended purpose      | Suggestions for you to check and confirm before saving |
| Out-of-scope use      | Not for filing GST returns automatically; not for identity documents |
| Known limitations     | Less accurate on blurred photos, handwriting and non-English invoices; can misread digits |
| Performance           | About 98% of fields correct on our test set of 600 invoices |
| Human review expected | Check every highlighted field, especially GSTIN and amounts, before you confirm |
| AI disclosure         | Fields filled by AI are labelled "Suggested by AI — please check" |
| Contact               | In-app link "Report a problem with AI suggestions", or `ai-feedback@vardhakapay.example`; reports are acknowledged within 1 hour (see the [Incidents Log](../../incidents/incidents_log.md)) |

---

## Conclusion and Approval

- **Overall Risk Level**: Medium (after measures)
- **Do the benefits justify the residual harms?** ☑ Yes ☐ No
- **Recommendation**: Approve with conditions
- **Conditions (if any)**: Complete ACT-013 (provider terms) and ACT-015 (prompt-injection suite) by their due dates; re-assess before any model version change.

| **Role**              | **Name**          | **Signature** | **Date**    |
|-----------------------|-------------------|---------------|-------------|
| Assessor              | Sanjana Reddy | *signed* | 2026-10-20 |
| CTO                   | Rohan Iyer | *signed* | 2026-10-21 |
| CISO                  | Vikram Nair | *signed* | 2026-10-21 |
