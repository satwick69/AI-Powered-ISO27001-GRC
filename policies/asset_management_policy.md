# Asset Management Policy

## 1. Purpose
This policy establishes the requirements for managing Vardhaka Pay's assets to ensure their protection, appropriate usage, and compliance with **ISO 27001:2022 (Controls A.5.9 — Inventory of information and other associated assets, A.5.10 — Acceptable use, A.5.11 — Return of assets, and A.5.12 — Classification of information)**.

## 2. Scope
This policy applies to all assets owned or used by the Company. The asset types used in the [Assets Register](../run/registers/assets_register.md) are:
- **Information**: data, documents, source code, models, logs, backups.
- **Software**: applications, mobile apps, licences.
- **Physical**: laptops, network equipment.
- **Digital service**: cloud accounts, SaaS tools, web applications.
- **People**: teams with critical knowledge or access.
- **Facility**: the Bengaluru office.

## 3. Policy Statements
### 3.1 Inventory of Assets
- Maintain an up-to-date inventory of all assets in the [Assets Register](../run/registers/assets_register.md), including their type, classification, location, and assigned owner.
- **Review frequency: every 12 months.** Every asset's entry shall be reviewed at least annually (every 12 months), and the `Last reviewed` date updated.
- Laptops are reconciled **quarterly** against the Jamf device list; cloud resources are discovered continuously by AWS Config, so new systems cannot be missed.
- New assets are added when they are bought or created (for example, a new SaaS tool is added when its supplier review is approved).

### 3.2 Ownership and Classification
Every asset shall have an assigned owner (a role from the [Roles and Responsibilities Policy](roles_and_responsibilities_policy.md)) responsible for its management, security, and classification. Classification shall follow the [Data Classification Policy](data_classification_policy.md).

### 3.3 Acceptable Use
Acceptable use rules for all asset types are defined in the [Acceptable Use Policy](acceptable_use_policy.md). Employees are trained on them when they join and every year.

### 3.4 Protection of Assets
Implement controls to protect assets against unauthorized access, destruction, modification, or interference, according to their classification (for example, encryption and MFA for TLP:AMBER and above).

### 3.5 Return of Assets
Leavers return their laptop, security key and badge on their last working day, as listed in the [Onboarding and Offboarding Procedure](../procedures/onboarding_offboarding_procedure.md). Unreturned laptops are locked and wiped remotely through Jamf.

### 3.6 Disposal of Assets
Dispose of assets securely according to the [Disposal and Destruction Policy](disposal_destruction_policy.md) and record each disposal in the [Asset Disposal Log](../run/logs/asset_disposal_log.md).

## 4. Compliance
Non-compliance with this policy may result in disciplinary action, up to and including termination of employment or contracts.

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | COO | ISMS Owner | Initial version |
| 1.1 | 2026-11-27 | COO | ISMS Owner | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): asset types matched to the register, explicit 12-month review frequency, quarterly laptop reconciliation with Jamf, AWS Config discovery, return of assets, link to the new Asset Disposal Log |
