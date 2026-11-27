# Disposal and Destruction Policy

## 1. Purpose
This policy establishes guidelines for the **secure disposal and destruction** of information assets to prevent unauthorized access, data breaches, and compliance violations. This policy aligns with **ISO 27001:2022 (Controls A.5.11 — Return of assets, A.7.10 — Storage media, A.7.14 — Secure disposal or re-use of equipment, and A.8.10 — Information deletion)**.

---

## 2. Scope
This policy applies to:
- All employees, contractors, and third-party suppliers.
- All information assets, including:
  - Physical assets (laptops, security keys, USB drives, office network equipment, paper documents).
  - Digital assets (data, software, backups, cloud resources).

Vardhaka Pay owns no servers or data-centre disks; disposal of AWS storage media is AWS's responsibility under the shared responsibility model (see the [Cloud Security Policy](cloud_security_policy.md)).

---

## 3. Policy Statements
### 3.1 Data Classification
All assets shall be classified and handled according to the [Data Classification Policy](data_classification_policy.md) before disposal.

### 3.2 Physical Asset Disposal
- **Laptops (re-use within the Company)**: Jamf "Erase All Content and Settings" (which destroys the FileVault encryption keys), then re-enrolment before issuing to another employee.
- **Laptops (leaving the Company)**: wiped as above, then handed to a **certified e-waste recycler** authorised under India's E-Waste (Management) Rules, who provides a certificate of destruction.
- **Removable media**: Company data shall not be stored on USB drives. Any found shall be wiped or physically destroyed.
- **Paper Documents**:
  - Use cross-cut shredders for **TLP:AMBER** or **TLP:RED** documents.

### 3.3 Digital Asset Disposal
- **Data Deletion**:
  - Data in AWS is deleted through the application, lifecycle rules or resource deletion; because all storage is encrypted with KMS, deleting the data and its key copies makes it unrecoverable.
  - Overwriting tools are not needed on SSDs with full-disk encryption; cryptographic erasure is used instead.
- **Cloud resources**: Decommissioned databases, buckets and accounts are deleted through Terraform after a final backup decision is recorded.
- **SaaS accounts**: When a SaaS tool is retired, Company data is exported or deleted and written confirmation of deletion is requested from the supplier.

### 3.4 Third-Party Disposal
- Use **certified third-party suppliers** for disposal of physical assets.
- Ensure suppliers sign a **confidentiality agreement** and provide a **certificate of destruction**.

### 3.5 Documentation
- Document all disposal and destruction of devices and physical media in the [Asset Disposal Log](../run/logs/asset_disposal_log.md).
- The log shall include:
  - Asset ID, description and classification.
  - Disposal method.
  - Date of disposal.
  - Name of the person responsible.
  - Certificate of destruction reference (if applicable).
- Update the [Assets Register](../run/registers/assets_register.md) status to `Disposed`.

---

## 4. Compliance
Non-compliance with this policy may result in disciplinary action, up to and including termination of employment or contracts, and legal penalties where applicable.

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | COO | ISMS Owner | Initial version |
| 1.1 | 2026-11-27 | COO | ISMS Owner | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): no owned servers (AWS shared responsibility), Jamf wipe and cryptographic erasure for laptops, certified e-waste recycler under India's E-Waste Rules, cloud and SaaS disposal, link to the new Asset Disposal Log and asset register status |
