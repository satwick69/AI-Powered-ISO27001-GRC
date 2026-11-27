# Asset Register

> **Illustrative sample data — fictional organisation.** Assets, owners and review dates are realistic
> examples for the fictional company Vardhaka Pay.

Inventory of information assets. One row per asset. Update rows in place when status or classification changes.

Asset types are defined in the [Asset Management Policy](../../policies/asset_management_policy.md). Classification labels follow the [Data Classification Policy](../../policies/data_classification_policy.md). Every asset must be reviewed at least every 12 months.

| Asset ID | Asset name | Type | Owner | Classification | Location | Status | Last reviewed | Notes |
|----------|-----------|------|-------|---------------|----------|--------|---------------|-------|
| AST-001 | Merchant account data (business name, GSTIN, PAN, contact details) | Information | CTO | TLP:AMBER | AWS RDS PostgreSQL, Mumbai | Active | 2026-10-15 | Personal data under the DPDP Act |
| AST-002 | Merchant payout bank account details | Information | COO | TLP:RED | AWS RDS (field-level encryption with AWS KMS), Mumbai | Active | 2026-10-15 | Changes need two-person verification (VP-RISK-002) |
| AST-003 | Buyer and payer details on invoices (names, phone numbers, addresses) | Information | CTO | TLP:AMBER | AWS RDS, Mumbai | Active | 2026-10-15 | Personal data of people who are not Vardhaka Pay customers |
| AST-004 | Payment status and reconciliation data | Information | CTO | TLP:AMBER | AWS RDS, Mumbai | Active | 2026-10-15 | Payment system data, kept in India |
| AST-005 | Uploaded invoice files (PDF and photos) | Information | Head of Data & AI | TLP:AMBER | AWS S3, Mumbai | Active | 2026-10-15 | Sent to the invoice extraction model (AI-002) |
| AST-006 | Application, audit and security logs | Information | CISO | TLP:AMBER | AWS CloudWatch and S3, Mumbai | Active | 2026-10-15 | Kept at least 180 days in India (CERT-In) |
| AST-007 | Production database backups | Information | CTO | TLP:AMBER | AWS Backup, Mumbai and Hyderabad | Active | 2026-10-15 | Restore tested quarterly |
| AST-008 | Encryption keys and application secrets | Information | CTO | TLP:RED | AWS KMS and AWS Secrets Manager | Active | 2026-10-15 | Access limited to named administrators |
| AST-009 | Source code | Information | CTO | TLP:AMBER+STRICT | GitHub (organisation: vardhaka-pay) | Active | 2026-10-15 | Branch protection on all production repositories |
| AST-010 | Forecasting model and training data | Information | Head of Data & AI | TLP:AMBER+STRICT | AWS S3 and SageMaker, Mumbai | Active | 2026-10-15 | AI system AI-001 |
| AST-011 | Employee HR records | Information | CPO | TLP:AMBER+STRICT | HR system (SaaS) and Google Drive | Active | 2026-09-30 | Personal data of employees |
| AST-012 | Contracts with partners and suppliers | Information | DPO | TLP:AMBER+STRICT | Google Drive (Legal shared drive) | Active | 2026-09-30 | — |
| AST-013 | ISMS documentation (this repository) | Information | ISMS Owner | TLP:GREEN | GitHub | Active | 2026-11-27 | Git is the audit trail |
| AST-014 | Vardhaka Pay web application and public APIs | Digital service | CTO | TLP:AMBER | AWS ECS, Mumbai | Active | 2026-10-15 | Internet-facing |
| AST-015 | Vardhaka Pay Android and iOS apps | Software | CTO | TLP:GREEN | Google Play and Apple App Store | Active | 2026-10-15 | Published binaries are public; signing keys are AST-008 |
| AST-016 | AWS production account | Digital service | CTO | TLP:AMBER | AWS ap-south-1 (Mumbai) | Active | 2026-10-15 | Root account locked; access through SSO |
| AST-017 | AWS disaster recovery account | Digital service | CTO | TLP:AMBER | AWS ap-south-2 (Hyderabad) | Active | 2026-10-15 | DR test planned (ACT-009) |
| AST-018 | Google Workspace (email, identity provider, documents) | Digital service | IT Administrator | TLP:AMBER | Google Cloud | Active | 2026-10-01 | SSO and MFA for all staff |
| AST-019 | GitHub organisation and GitHub Actions | Digital service | CTO | TLP:AMBER | GitHub | Active | 2026-10-01 | — |
| AST-020 | Slack workspace | Digital service | IT Administrator | TLP:GREEN | Slack | Active | 2026-10-01 | Incident channels |
| AST-021 | Jira | Digital service | CTO | TLP:GREEN | Atlassian Cloud | Active | 2026-10-01 | — |
| AST-022 | Password manager | Software | IT Administrator | TLP:RED | Bitwarden (managed) | Active | 2026-10-01 | Shared credentials only through vaults |
| AST-023 | Company MacBooks (about 90 devices) | Physical | IT Administrator | TLP:AMBER | Staff (office and home) | Active | 2026-11-01 | Managed by Jamf; encryption verification in progress (ACT-016) |
| AST-024 | Bengaluru office network (firewall, Wi-Fi) | Physical | IT Administrator | TLP:GREEN | Bengaluru office | Active | 2026-09-15 | Separate guest Wi-Fi |
| AST-025 | Bengaluru head office | Facility | COO | TLP:GREEN | Bengaluru | Active | 2026-09-15 | Badge access |
| AST-026 | Security and IT team | People | CISO | TLP:GREEN | Bengaluru and remote | Active | 2026-11-01 | Key person risk (VP-RISK-017) |
| AST-027 | Customer Success team | People | COO | TLP:GREEN | Bengaluru | Active | 2026-11-01 | Can view merchant data; cannot change payout accounts alone |

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | CTO | CEO | Initial version |
| 1.1 | 2026-11-27 | CTO | CEO | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): 27 assets across information, digital services, software, physical, facility and people types (sample data) |
