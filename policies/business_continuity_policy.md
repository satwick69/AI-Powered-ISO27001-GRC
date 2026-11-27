# Business Continuity and Disaster Recovery Policy

## 1. Purpose
This policy ensures the resilience of Vardhaka Pay by establishing a framework for business continuity and disaster recovery (BC/DR) in alignment with **ISO 27001:2022 (Controls A.5.29 — Information security during disruption, A.5.30 — ICT readiness for business continuity, and A.8.14 — Redundancy of information processing facilities)**. The goal is to keep merchants able to collect payments and protect critical assets during unforeseen events.

---

## 2. Scope
This policy applies to:
- All employees, contractors, and third-party suppliers.
- All critical business processes, systems, and data.
- All locations where business operations are conducted (the Bengaluru office, remote work, AWS Mumbai and Hyderabad).

---

## 3. Policy Statements
### 3.1 Business Impact Analysis (BIA)
- Conduct a **Business Impact Analysis (BIA)** annually to identify critical business processes and their recovery priorities.
- The current recovery objectives are:

| Process / system | Priority | Recovery Time Objective (RTO) | Recovery Point Objective (RPO) |
|------------------|----------|-------------------------------|--------------------------------|
| *Vardhaka Collect* — payment links, UPI collection, payment status | 1 | 4 hours | 15 minutes |
| Merchant login and payouts information | 1 | 4 hours | 15 minutes |
| *Vardhaka Invoice* — invoicing and GST e-invoices | 2 | 8 hours | 15 minutes |
| Customer support | 2 | 8 hours | — |
| *Vardhaka Insights* — AI forecasting and invoice extraction | 3 | 48 hours | 24 hours |
| Internal tools (Jira, analytics) | 3 | 72 hours | 24 hours |

### 3.2 Business Continuity Plan (BCP)
- Maintain the **[Business Continuity Plan](../procedures/business_continuity_plan.md)**, which includes:
  - Roles and responsibilities during a disruption.
  - Communication protocols for internal and external stakeholders (merchants, payment partners, regulators).
  - Procedures for maintaining critical operations, including when the office or a key supplier is unavailable.
  - Recovery strategies for IT systems, data, and facilities.

### 3.3 Disaster Recovery Plan (DRP)
- Maintain the **[Disaster Recovery Plan](../procedures/disaster_recovery_plan.md)** for IT systems and data, including:
  - Backup and restoration procedures (see the [Backup Procedure](../procedures/backup_procedure.md)).
  - Production runs across multiple AWS Availability Zones in Mumbai; the **AWS Hyderabad region** is the alternate processing site, with backups and infrastructure-as-code ready to rebuild there.
  - Failover and redundancy mechanisms.

### 3.4 Information Security During Disruption
- Security controls (MFA, encryption, logging, change approval) stay in force during a disruption; emergency changes follow the emergency route in the [Change Management Policy](change_management_policy.md).

### 3.5 Testing and Exercises
- Conduct **annual tests** of the BCP and DRP, including a tabletop exercise and a technical failover test to Hyderabad (planned — ACT-009).
- Document test results and update plans based on findings.

### 3.6 Training and Awareness
- Provide **annual training** to employees on their roles during a disruption.
- Conduct **awareness campaigns** to ensure preparedness.

### 3.7 Third-Party Continuity
- Critical suppliers (AWS, the payment aggregator, the partner bank) must have BC/DR plans; their recovery commitments are checked during supplier reviews.
- Include BC/DR requirements in supplier contracts.

---

## 4. Compliance
Non-compliance with this policy may result in disciplinary action, up to and including termination of employment or contracts.

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | COO | ISMS Owner | Initial version |
| 1.1 | 2026-11-27 | COO | ISMS Owner | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): BIA with RTO and RPO per product, multi-AZ Mumbai with Hyderabad as alternate site, information security during disruption (A.5.29), annual tabletop and failover tests, critical supplier continuity |
