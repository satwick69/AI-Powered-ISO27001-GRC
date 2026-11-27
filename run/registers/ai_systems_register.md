# AI Systems Register

> **Illustrative sample data — fictional organisation.** AI systems are examples for the fictional company Vardhaka Pay.

Inventory of AI systems in use or under development. One row per system. Update rows in place when status or classification changes. Governed by the [AI Management System Policy](../../iso42001/policies/aims_policy.md); every active system needs an impact assessment based on the [AI System Impact Assessment Template](../../iso42001/procedures/ai_system_impact_assessment_template.md).

| AI System ID | Name | Owner | Intended purpose | Deployment Context | Risk Level | Status | Last reviewed | Impact Assessment Link | Notes |
|--------------|------|-------|---------|--------------------|------------|--------|---------------|------------------------|-------|
| AI-001 | Cash-flow Forecaster | Head of Data & AI | Predicts a merchant's expected incoming payments for the next 30 days from their own invoice and payment history, shown as a chart in *Vardhaka Insights*. Advisory only; not used for credit or lending decisions | In-house gradient-boosted model, trained and hosted on AWS (Mumbai); customer-facing | Medium | Active | 2026-10-20 | Pending — see Notes | Built in-house. Impact assessment to be completed |
| AI-002 | Invoice Data Extractor | Head of Data & AI | Reads uploaded invoice files and suggests field values (supplier, GSTIN, amounts, dates) for the user to confirm before saving | Third-party LLM through Amazon Bedrock (Mumbai region); customer-facing | High | Active | 2026-10-20 | Pending — see Notes | Third-party model. Risks VP-RISK-013, 014, 015. Impact assessment to be completed |
| AI-003 | GitHub Copilot Business | CTO | Code suggestions for engineers inside their editor | SaaS developer tool; internal use only | Low | Active | 2026-10-20 | Pending — see Notes | Engineers remain responsible for reviewed code; secret scanning applies |
| AI-004 | Support Reply Assistant | Head of Data & AI | Drafts replies to customer support tickets for agents to edit and send | Prototype; not in production | — | Under evaluation | 2026-10-20 | — | No customer data used until an impact assessment is approved |

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | CTO | CEO | Initial version |
| 1.1 | 2026-11-27 | CTO | CEO | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): four AI systems (built, bought, internal tool, prototype) with intended purpose and risk level (sample data) |
