# ISO 27001:2022 Risk Assessment Procedure

## **1. Purpose**
This procedure outlines the methodology Vardhaka Pay uses for identifying, assessing, and treating information security risks in accordance with **ISO 27001:2022**. It ensures that risks are managed systematically to protect the confidentiality, integrity, and availability of information assets, and that decisions follow the risk appetite in the [Risk Assessment Policy](../policies/risk_assessment_policy.md).

---

## **2. Scope**
This procedure applies to:
- All information assets listed in the [Assets Register](../run/registers/assets_register.md), including AI systems in the [AI Systems Register](../run/registers/ai_systems_register.md).
- All employees, contractors, and third-party suppliers with access to Company information.
- All processes, systems, and technologies used to store, process, or transmit information.

---

## **3. Risk Assessment Methodology**

### **3.0 Risk Criteria**
The risk criteria below are approved by the CEO and apply to the FY 2026-27 risk assessment. They define the scales used to assess likelihood and impact, and the threshold above which risks require treatment.

**Likelihood:**

| Level | Definition |
|---|---|
| **High** | Can occur about once a year or more, or has already happened to the Company or to similar Indian fintechs in the last year |
| **Medium** | Can occur about once every 2 to 5 years |
| **Low** | Unlikely to occur more than once every 10 years |

**Impact** (the highest applicable dimension drives the level):

| Level | Financial | Personal data | Payments | Availability | Regulatory and contractual | Reputation |
|---|---|---|---|---|---|---|
| **High** | Loss above ₹50 lakh, or any loss of customer funds | Breach of bank account details, or of personal data of more than 1,000 people | Any diverted or wrongly executed payout | *Collect* down more than 4 hours, or other products down more than 48 hours | Missed CERT-In or DPDP deadline; penalty likely; partner could suspend the service | National media coverage; loss of a major partner |
| **Medium** | ₹5 lakh to ₹50 lakh | Breach of other personal data of up to 1,000 people | Payment delays without loss | *Collect* down 1 to 4 hours, or other products 4 to 48 hours | Regulator or partner enquiry possible | Customer complaints on social media; some churn |
| **Low** | Below ₹5 lakh | No personal data at risk | No effect on payments | *Collect* down less than 1 hour, or other products less than 4 hours | No regulatory or contractual implication | Negligible |

**Risk acceptance threshold:**

| Risk Level | Decision |
|---|---|
| **Low** | Acceptable — log and monitor |
| **Medium** | Treatment required in the *very low* appetite categories (customer and personal data, payment integrity, regulatory). In other categories, may be accepted by the risk owner with documented justification, within the limits of the [Risk Assessment Policy](../policies/risk_assessment_policy.md) |
| **High** | Treatment required; acceptance only with explicit written sign-off by the **CEO** and a review date |

### **3.1 Risk Identification**
- **Assets**: Identify information assets from the Assets Register (e.g., data, systems, hardware, software, people, suppliers).
- **Threats**: Identify potential threats (e.g., account takeover, payment fraud, cyberattacks, human error, natural disasters). Use the [Threat Intelligence Log](../run/logs/threat_intel_log.md) and incident history.
- **Weaknesses**: Identify weaknesses — technical or organisational — that could be exploited by threats (e.g., unpatched software, lack of MFA, manual verification steps).
- **Impacts**: Determine the potential impact of a security incident using the impact table in 3.0.
- **Category**: Assign one risk category from the [Risk Assessment Policy](../policies/risk_assessment_policy.md) appetite table.
- **Owner**: Assign a named role as owner of each identified risk, responsible for deciding and driving the treatment.
- **AI Specificity**: Classify each risk according to how directly it relates to AI systems, using one of three values:
  - `None`: The risk has no meaningful connection to AI systems or their use.
  - `Indirect`: The risk originates independently of AI but also applies to AI systems (e.g., unauthorized access, supply chain attack).
  - `Direct`: The risk only exists because of AI systems (e.g., model poisoning, hallucination, prompt injection, training data leakage).
- **Risk ID**: Number risks `VP-RISK-NNN`. IDs are never reused.

### **3.2 Risk Analysis**
- **Likelihood**: Assess the likelihood of a risk occurring (Low, Medium, High) using the table in 3.0.
- **Impact**: Assess the impact of a risk if it occurs (Low, Medium, High) using the table in 3.0.
- **Risk Level**: Calculate the risk level using the **Risk Matrix** in Section 5.

### **3.3 Risk Evaluation**
- Compare the risk level against the **risk appetite** for the risk's category.
- Determine whether the risk is **acceptable** or requires **treatment**.

### **3.4 Risk Treatment**
- **Options**: 
  - **Mitigate**: Implement controls to reduce the risk.
  - **Accept**: Accept the risk if it is within the risk appetite.
  - **Avoid**: Eliminate the risk by discontinuing or not starting the activity.
  - **Transfer**: Transfer the risk (e.g., via insurance or outsourcing).
- **Controls**: Select controls from **Annex A of ISO 27001:2022** to mitigate risks. Record the selected control identifiers in the **Treatment controls** column of the [Risk Register](risks_register.md) — this is the single source of truth for the risk-to-control mapping. Risks treated by **Accept**, **Avoid**, or **Transfer** do not require controls.
  - Identifiers are written bare for ISO 27001 (`A.8.5`), and prefixed for overlays: `42001:A.6.2.4` for ISO 42001, `recyf:3.A.2` for NIS 2 / ReCyF. The prefix is required because ISO 42001 Annex A also numbers controls `A.5.x`–`A.8.x`.
  - The reverse view — which risks justify a given control — is **derived** from this column, never stored separately. The [Statement of Applicability](../statement_of_applicability.md) records only *why* a control is in scope (its **Inclusion / exclusion justification**), not which specific risks drive it.
- **Treatment plan**: Every risk treated by Mitigate or Transfer whose treatment is not yet complete has at least one action in the [Actions Register](../run/registers/actions_register.md), with an owner and a due date. The action IDs are recorded in the **Treatment rationale** column.
- **Residual risk**: After treatment is applied, evaluate the remaining risk level and obtain formal acceptance from the risk owner (or the CEO if the residual risk is High). Document the residual risk level in the [Risk Register](risks_register.md). While treatment is still in progress, record the **target** residual level and mark it "(target)".

---

## **4. Roles and Responsibilities**
| **Role**               | **Responsibility**                                                                 |
|------------------------|------------------------------------------------------------------------------------|
| **ISMS Owner (COO)**   | Accountable for the risk process; ensures it complies with ISO 27001 and this procedure. |
| **CISO**               | Runs the risk assessment workshops, maintains the register, brings in threat intelligence. |
| **Risk owners**        | Decide and drive the treatment of their risks; accept residual risk within their authority. |
| **CTO, Head of Data & AI, DPO** | Provide technical, AI and legal input on threats, weaknesses and controls.  |
| **CEO**                | Approves the risk criteria; the only role that may accept a High risk.            |
| **Steering Committee** | Reviews High risks and treatment progress every quarter.                          |
| **Employees**          | Report risks and adhere to risk treatment measures.                               |

---

## **5. Risk Matrix**
| **Likelihood \ Impact** | **Low** | **Medium** | **High** |
|-----------------------|---------|------------|---------|
| **Low**               | Low     | Low        | Medium  |
| **Medium**            | Low     | Medium     | High    |
| **High**              | Medium  | High       | High    |

---

## **6. Risk Assessment Frequency**
- The frequency of risk assessments and register reviews is defined in the [Risk Assessment Policy](../policies/risk_assessment_policy.md).

---

## **7. Documentation**
- **[Risk Register](risks_register.md)**: Document all identified risks, their assessment, and treatment plans.
- **[Actions Register](../run/registers/actions_register.md)**: Track the treatment actions.
- **Risk findings and recommendations** are presented at the annual management review using the **[Management Review Template](../procedures/management_review_template.md)**.

---

## **8. Review and Improvement**
- This procedure will be reviewed every 12 months or after significant changes to ensure its effectiveness.
- Feedback from risk assessments will be used to improve the procedure.

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | ISMS Owner | ISMS Owner | Initial version |
| 1.1 | 2026-11-27 | ISMS Owner | CEO | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): fintech impact scales (INR losses, personal data, payments, availability, regulatory), appetite-based acceptance thresholds, risk categories and IDs, link from treatment to the actions register, target residual risk, Vardhaka Pay roles |
