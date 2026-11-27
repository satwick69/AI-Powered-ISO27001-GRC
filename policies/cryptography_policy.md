# Cryptography Policy

## 1. Purpose
This policy ensures the secure use of cryptographic controls to protect the confidentiality, integrity, and availability of Vardhaka Pay's information in alignment with **ISO 27001:2022 (Control A.8.24 — Use of cryptography)**.

## 2. Scope
This policy applies to all employees, contractors, and third parties who use cryptographic controls to protect the Company's information assets, and to all systems in the [Assets Register](../run/registers/assets_register.md).

## 3. Policy Statements
### 3.1 Encryption Standards
- **Data at Rest**: All data stores (RDS, S3, EBS volumes, backups) are encrypted with **AES-256 using AWS KMS customer-managed keys**. Laptops use **FileVault** full-disk encryption, enforced and reported by Jamf.
- **Field-level encryption**: Payout bank account numbers (TLP:RED) are additionally encrypted at application level with a separate KMS key, so database administrators cannot read them.
- **Data in Transit**: Use **TLS 1.2 or higher** (TLS 1.3 preferred) for all connections, internal and external. Public endpoints use HSTS. Connections to the partner payment aggregator use mutual TLS and request signing as specified by the partner.
- **Passwords**: Passwords are managed using **Bitwarden (managed service)**, which uses:
  - **End-to-end, zero-knowledge encryption** (AES-CBC 256-bit).
  - **Key Derivation Functions**: PBKDF2 SHA-256 or Argon2id.
  - **HMAC authentication** for data integrity.
  - **FIPS 140-compliant cryptography libraries**.
- Application user passwords, where used, are hashed with **Argon2id** or **bcrypt**; never stored in reversible form.

### 3.2 Key Management
- Encryption keys shall be stored in **AWS KMS**; application secrets in **AWS Secrets Manager**. Keys never leave KMS in plain form.
- Customer-managed KMS keys have **automatic annual rotation** enabled; keys are rotated immediately after a suspected compromise.
- Use of keys is limited by key policies to named roles; key administration and key use are separate permissions.
- Disabling or deleting a key requires CTO approval and a 30-day waiting period.

### 3.3 Certificates
- Public TLS certificates are issued and **renewed automatically by AWS Certificate Manager**; certificate expiry is monitored (see the TLS expiry check in `checks/`).
- Only approved certificate authorities may issue certificates for Company domains (CAA DNS records).

### 3.4 Digital Signatures
- Mobile app releases are signed with keys held in the app stores' signing services.
- Webhooks from the payment aggregator are verified with their signature before being processed.
- Use digital signatures (e.g., RSA-2048 or ECDSA P-256) to verify the authenticity and integrity of critical documents and transactions.

### 3.5 Prohibited Practices
- Do not use deprecated algorithms (e.g., DES, 3DES, RC4, MD5, SHA-1) or TLS versions below 1.2.
- Do not hardcode encryption keys or secrets in source code or configuration files (enforced by GitHub secret scanning and gitleaks).
- Do not create custom cryptographic algorithms.

## 4. Compliance
Non-compliance with this policy may result in disciplinary action, up to and including termination of employment or contracts.

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | CTO | ISMS Owner | Initial version |
| 1.1 | 2026-11-27 | CTO | ISMS Owner | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): AWS KMS customer-managed keys with annual rotation, field-level encryption of bank accounts, FileVault, mutual TLS with the payment aggregator, ACM certificates and CAA records, webhook signature checks, password hashing |
