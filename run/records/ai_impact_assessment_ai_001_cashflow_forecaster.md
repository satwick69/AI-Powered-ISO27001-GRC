# AI System Impact Assessment — AI-001 Cash-flow Forecaster

> **Illustrative sample data — fictional organisation.** A completed [AI System Impact Assessment Template](../../iso42001/procedures/ai_system_impact_assessment_template.md)
> for the fictional company Vardhaka Pay. Evaluation figures are invented for the example.

**Assessment ID**: AIA-2026-001
**Date**: 2026-10-15
**Assessor**: Sanjana Reddy, Head of Data & AI
**Review Date**: 2027-10-15 (or before retraining with new features)

---

## AI System Information

| **Field**             | **Details**                          |
|-----------------------|--------------------------------------|
| AI System ID          | AI-001 ([AI Systems Register](../registers/ai_systems_register.md)) |
| System Name           | Cash-flow Forecaster |
| System version covered | Model v1.4 (retrained monthly on the same features) |
| Lifecycle stage       | In operation |
| Owner                 | Head of Data & AI |
| Intended purpose      | Show a merchant the expected incoming payments for the next 30 days, based on their own invoices and payment history, to help them plan |
| Functionalities and capabilities | A chart with an expected range; no automatic action, no credit or lending decision |
| Unintended or out-of-scope uses | Credit scoring, lending decisions, sharing forecasts with lenders or partners |
| AI Specificity        | Direct |

---

## Data

| **Field**             | **Details**                          |
|-----------------------|--------------------------------------|
| Data categories used  | Invoice dates, amounts and due dates; payment dates; buyer IDs (pseudonymised). No buyer names or contact details |
| Classification        | TLP:AMBER+STRICT (training data) per the [Data Classification Policy](../../policies/data_classification_policy.md) |
| Sources and provenance| Merchants' own data in Vardhaka Invoice and Vardhaka Collect, processed under the terms of service for providing *Vardhaka Insights* |
| Known quality concerns| New merchants have little history; seasonal businesses (festival-season sellers) are harder to forecast |

---

## Algorithm and Model

| **Field**             | **Details**                          |
|-----------------------|--------------------------------------|
| Model(s) used         | Gradient-boosted regression model with prediction intervals |
| Provider              | Internal |
| Development approach  | Trained in-house on AWS (Mumbai) |
| Change and update handling | Monthly retraining with the same features is a Standard change if evaluation thresholds are met; new features or data sources are Significant changes and trigger re-assessment |

---

## Deployment Environment

| **Field**             | **Details**                          |
|-----------------------|--------------------------------------|
| Deployment context    | Customer-facing product feature (*Vardhaka Insights* dashboard) |
| Geographical areas    | India only |
| Languages supported   | Interface in English and Hindi |
| Environmental constraints | Forecasts shown only to merchants with at least 3 months of history |

---

## Interested Parties

| **Party**             | **Directly affected** | **Stake or how affected** |
|-----------------------|-----------------------|---------------------------|
| Employees             | No | — |
| Customers (merchants) | Yes | Plan purchases and salaries using the forecast |
| Vulnerable groups     | Yes — micro-businesses with thin cash buffers | Could be harmed most by an over-optimistic forecast |
| Third parties / partners | No | Forecasts are not shared |
| Regulators            | No | — |
| Society / public      | No (indirect) | Financial resilience of small businesses |

---

## Impacts

### Benefits

| **Potential Benefit**                     | **Who Benefits** | **Likelihood** | **Significance** | **Notes** |
|------------------------------------------|------------------|----------------|------------------|-----------|
| Improved accuracy or consistency         | Merchants | Medium | Medium | Better than guessing from memory |
| Efficiency or cost reduction             | Merchants | Medium | Medium | Planning without an accountant |
| Improved accessibility or service access | Micro-businesses | Medium | Medium | Financial planning tools usually reserved for larger firms |

### Harms

| **Potential Harm**                        | **Who is Harmed** | **Likelihood** | **Severity** | **Risk Level** | **Notes** |
|------------------------------------------|-------------------|----------------|--------------|----------------|-----------|
| Discriminatory or biased output          | Merchants with little or irregular history | Medium | Low | Low | Less accurate forecasts, shown with wider ranges; not used for decisions about the merchant |
| Privacy violation or data leakage        | Merchants and buyers | Low | Medium | Low | Each merchant sees only their own forecast; buyer IDs pseudonymised |
| Incorrect or misleading output (hallucination) | Merchants | Medium | Medium | Medium | Over-optimistic forecast could lead to overspending |
| Psychological harm                       | Merchants | Low | Low | Low | A pessimistic forecast could cause worry; ranges and explanations reduce this |
| Financial harm                           | Merchants | Low | Medium | Low | Advice only; disclaimers shown |
| Environmental impact                     | Society | Low | Low | Low | Small monthly training job |
| Societal harm                            | Small-business community | Low | Low | Low | Not used for credit, so no effect on access to finance |

---

## Failure Modes and Foreseeable Misuse

| **Failure or Misuse**                     | **How it could occur** | **Resulting Harm** | **Detection** |
|------------------------------------------|------------------------|--------------------|---------------|
| Data drift | Festival seasons, GST rate changes | Wrong forecasts | Quarterly accuracy review; drift alerts |
| Misuse as a credit score | A future partner asks to use forecasts | Unfair lending decisions | Out of scope; any such use needs a new assessment and CEO approval |

---

## Evaluation

| **What was tested** | **Test set or method** | **Metric** | **Result** | **Threshold met** | **Date** | **Run by** |
|---------------------|------------------------|------------|------------|-------------------|----------|------------|
| 30-day forecast error | Back-test on 2,000 merchants, last 6 months | Median absolute percentage error | 14% | Yes (≤ 20%) | 2026-10-10 | Data & AI team |
| Coverage of prediction range | Same | Actual value inside the 80% range | 79% | Yes (≥ 75%) | 2026-10-10 | Data & AI team |
| Accuracy for merchants with 3–6 months of history | Subset of 300 merchants | Median absolute percentage error | 24% | No — shown with wider ranges and a "limited history" note | 2026-10-10 | Data & AI team |

---

## Measures

| **Addresses**         | **Measure**                          | **Owner**   | **Status**  |
|-----------------------|--------------------------------------|-------------|-------------|
| Incorrect output | Ranges instead of single numbers; "limited history" notice; quarterly accuracy review | Head of Data & AI | Implemented |
| Misuse | Forecasts never shared outside the merchant's account; out-of-scope uses listed | CTO | Implemented |

### Human Oversight

- **Is human review required before acting on AI outputs?** ☑ Yes ☐ No
- **If yes, describe the review process:** The forecast is advice only; the merchant decides what to do. No automated action is taken.
- **Are AI decisions logged and auditable?** ☑ Yes ☐ No — model version and inputs recorded for each forecast run.
- **Is the AI system disclosed to affected parties?** ☑ Yes ☐ No — "AI forecast" label and an explanation page.

---

## Information for Users

| **Field**             | **Details**                          |
|-----------------------|--------------------------------------|
| What the system does  | Estimates how much money you are likely to receive in the next 30 days |
| Intended purpose      | Help with planning; it is not financial advice or a credit assessment |
| Out-of-scope use      | Not for loans or credit decisions |
| Known limitations     | Less accurate if you have less than 6 months of history or very seasonal sales |
| Performance           | Typical error about 14% for businesses with longer history |
| Human review expected | Treat the forecast as a range, not a promise |
| AI disclosure         | The chart is labelled "AI forecast" |
| Contact               | In-app link "Report a problem with AI suggestions", or `ai-feedback@vardhakapay.example`; reports are acknowledged within 1 hour (see the [Incidents Log](../../incidents/incidents_log.md)) |

---

## Conclusion and Approval

- **Overall Risk Level**: Low
- **Do the benefits justify the residual harms?** ☑ Yes ☐ No
- **Recommendation**: Approve
- **Conditions (if any)**: Re-assess before any use of forecasts outside the merchant's own account.

| **Role**              | **Name**          | **Signature** | **Date**    |
|-----------------------|-------------------|---------------|-------------|
| Assessor              | Sanjana Reddy | *signed* | 2026-10-15 |
| CTO                   | Rohan Iyer | *signed* | 2026-10-16 |
| CISO                  | Vikram Nair | *signed* | 2026-10-16 |
