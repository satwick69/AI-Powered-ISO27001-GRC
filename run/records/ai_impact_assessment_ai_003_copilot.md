# AI System Impact Assessment — AI-003 GitHub Copilot Business

> **Illustrative sample data — fictional organisation.** A completed [AI System Impact Assessment Template](../../iso42001/procedures/ai_system_impact_assessment_template.md)
> for the fictional company Vardhaka Pay (shortened, because the system is internal and low risk).

**Assessment ID**: AIA-2026-003
**Date**: 2026-10-20
**Assessor**: Sanjana Reddy, Head of Data & AI
**Review Date**: 2027-10-20

---

## AI System Information

| **Field**             | **Details**                          |
|-----------------------|--------------------------------------|
| AI System ID          | AI-003 ([AI Systems Register](../registers/ai_systems_register.md)) |
| System Name           | GitHub Copilot Business |
| System version covered | Service as provided under the Copilot Business plan |
| Lifecycle stage       | In operation |
| Owner                 | CTO |
| Intended purpose      | Code suggestions for engineers inside their editor |
| Functionalities and capabilities | Suggests code; cannot merge or deploy |
| Unintended or out-of-scope uses | Pasting customer data or secrets into prompts; using suggestions without review |
| AI Specificity        | Direct |

---

## Data

| **Field**             | **Details**                          |
|-----------------------|--------------------------------------|
| Data categories used  | Source code context from the open files; no customer data |
| Classification        | TLP:AMBER+STRICT (source code) |
| Sources and provenance| Company repositories |
| Known quality concerns| Suggestions can contain insecure patterns or outdated libraries |

---

## Algorithm and Model

| **Field**             | **Details**                          |
|-----------------------|--------------------------------------|
| Model(s) used         | Models chosen by the provider for Copilot |
| Provider              | GitHub — SUP-005 in the [Suppliers Register](../registers/suppliers_register.md); see the [supplier review](supplier_review_sup005_github_2026_07.md) |
| Development approach  | Off-the-shelf SaaS |
| Change and update handling | Provider changes are monitored through the product changelog; controls do not depend on a specific model because all code is reviewed and scanned |

---

## Deployment Environment

| **Field**             | **Details**                          |
|-----------------------|--------------------------------------|
| Deployment context    | Internal tool (not customer-facing) |
| Geographical areas    | Engineers in India |
| Languages supported   | Programming languages used by the Company |
| Environmental constraints | Business plan with organisation policies; public code matching filter on |

---

## Interested Parties

| **Party**             | **Directly affected** | **Stake or how affected** |
|-----------------------|-----------------------|---------------------------|
| Employees (engineers) | Yes | Productivity; responsibility for the code they accept |
| Customers (merchants) | No (indirect) | Security and quality of the product |
| Vulnerable groups     | No | — |
| Third parties / partners | No (indirect) | Open-source authors (licence of suggested code) |
| Regulators            | No | — |
| Society / public      | No (indirect) | Software supply-chain security |

---

## Impacts

### Benefits

| **Potential Benefit**                     | **Who Benefits** | **Likelihood** | **Significance** | **Notes** |
|------------------------------------------|------------------|----------------|------------------|-----------|
| Efficiency or cost reduction             | Engineers, Company | High | Medium | Faster routine coding and tests |

### Harms

| **Potential Harm**                        | **Who is Harmed** | **Likelihood** | **Severity** | **Risk Level** | **Notes** |
|------------------------------------------|-------------------|----------------|--------------|----------------|-----------|
| Discriminatory or biased output          | — | Low | Low | Low | Not applicable to code suggestions |
| Privacy violation or data leakage        | Company | Low | Medium | Low | Code not used for training under business terms; secrets blocked by secret scanning |
| Incorrect or misleading output (hallucination) | Customers (indirect) | Medium | Medium | Medium | Insecure or wrong code; caught by peer review, SAST and tests |
| Psychological harm                       | — | Low | Low | Low | None identified |
| Financial harm                           | Company | Low | Low | Low | — |
| Environmental impact                     | Society | Low | Low | Low | Shared service |
| Societal harm                            | Open-source community; software users | Low | Low | Low | Licence and supply-chain concerns reduced by the public code filter and licence scanning |

---

## Failure Modes and Foreseeable Misuse

| **Failure or Misuse**                     | **How it could occur** | **Resulting Harm** | **Detection** |
|------------------------------------------|------------------------|--------------------|---------------|
| Insecure suggestion accepted | Engineer accepts without thinking | Vulnerability | Peer review, Semgrep, tests |
| Secret pasted into a prompt | Debugging | Credential exposure | Training; secret scanning; rotation process |

---

## Evaluation

| **What was tested** | **Test set or method** | **Metric** | **Result** | **Threshold met** | **Date** | **Run by** |
|---------------------|------------------------|------------|------------|-------------------|----------|------------|
| Security of merged code | SAST findings per 1,000 merged lines, 3 months before and after adoption | High findings | No increase | Yes | 2026-10-12 | Security Engineer |

---

## Measures

| **Addresses**         | **Measure**                          | **Owner**   | **Status**  |
|-----------------------|--------------------------------------|-------------|-------------|
| Incorrect output | Branch protection, peer review, SAST, tests | CTO | Implemented |
| Data leakage | Business plan terms; secret scanning; training | CTO | Implemented |

### Human Oversight

- **Is human review required before acting on AI outputs?** ☑ Yes ☐ No
- **If yes, describe the review process:** Every change is reviewed by another engineer before merge.
- **Are AI decisions logged and auditable?** ☐ Yes ☑ No — suggestions are not logged; the reviewed code is in git.
- **Is the AI system disclosed to affected parties?** ☑ Yes ☐ No — engineers know they are using it.

---

## Information for Users

| **Field**             | **Details**                          |
|-----------------------|--------------------------------------|
| What the system does  | Suggests code in your editor |
| Intended purpose      | Help engineers write code faster |
| Out-of-scope use      | Never paste customer data or secrets |
| Known limitations     | Can suggest insecure or wrong code |
| Performance           | No increase in security findings since adoption |
| Human review expected | You own every line you accept; it is reviewed like any other code |
| AI disclosure         | Internal tool; all engineers trained |
| Contact               | Slack `#security` (internal tool — no external reporting route needed) |

---

## Conclusion and Approval

- **Overall Risk Level**: Low
- **Do the benefits justify the residual harms?** ☑ Yes ☐ No
- **Recommendation**: Approve

| **Role**              | **Name**          | **Signature** | **Date**    |
|-----------------------|-------------------|---------------|-------------|
| Assessor              | Sanjana Reddy | *signed* | 2026-10-20 |
| CTO                   | Rohan Iyer | *signed* | 2026-10-20 |
| CISO                  | Vikram Nair | *signed* | 2026-10-21 |
