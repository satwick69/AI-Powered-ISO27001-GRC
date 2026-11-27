# Cloud Security Policy

## 1. Purpose
This policy defines the information security requirements for the use of cloud services, in alignment with **ISO 27001:2022 (Control A.5.23 — Information security for use of cloud services)**. It ensures that cloud services are adopted, configured, and operated in a manner that protects the confidentiality, integrity, and availability of Vardhaka Pay and customer information.

---

## 2. Scope
This policy applies to all cloud services, including infrastructure (IaaS), platform (PaaS), and software (SaaS) services, regardless of whether they are used for production, development, or internal operations. It applies to all employees, contractors, and third parties who provision, configure, or use cloud services on behalf of the Company.

**Cloud providers in scope:** Amazon Web Services (the only infrastructure provider) and the SaaS services listed in the [Suppliers Register](../run/registers/suppliers_register.md).

---

## 3. Cloud Provider Assessment and Approval

- All cloud services shall be formally assessed and approved before use. Unapproved cloud services shall not be used to process or store Company or customer data.
- Cloud providers shall be assessed against the criteria defined in the **[Supplier Security Policy](supplier_security_policy.md)** and the **[Supplier Security Review Template](../procedures/supplier_security_review_template.md)**.
- Approved cloud providers are maintained in the [Suppliers Register](../run/registers/suppliers_register.md) and the cloud accounts in the [Assets Register](../run/registers/assets_register.md) (see **[Asset Management Policy](asset_management_policy.md)**).
- Cloud service agreements shall include provisions for security, data protection, incident notification, audit rights, data location, and data deletion upon termination.

---

## 4. Shared Responsibility Model

- The CTO is responsible for maintaining a documented understanding of the shared responsibility model for each cloud provider in use, defining which security controls are the provider's responsibility and which are the Company's.
- For AWS: AWS is responsible for the security **of** the cloud (data centres, hardware, the hypervisor, managed service infrastructure). Vardhaka Pay is responsible for security **in** the cloud: identity and access management, network configuration, encryption settings, application security, logging and backups. These Company-owned responsibilities are assigned in this policy and implemented by the CTO's team.
- Provider security certifications and assurance reports (e.g., ISO 27001, SOC 2, available from AWS Artifact) shall be reviewed annually to confirm continued compliance.

---

## 5. Data Classification and Residency

- Data stored or processed in cloud environments shall be classified in accordance with the **[Data Classification Policy](data_classification_policy.md)**.
- **TLP:AMBER and TLP:RED data shall only be stored in India**: AWS ap-south-1 (Mumbai) for production and ap-south-2 (Hyderabad) for disaster recovery. This meets the data localisation requirements passed down by the partner bank and payment aggregator for payment data.
- An AWS Organizations service control policy **denies the use of any other AWS region**, except for AWS global services that cannot be regionalised.
- Data residency requirements shall be verified before onboarding a new cloud provider, enabling a new cloud region, or sending data to a new AI model endpoint.

---

## 6. Access Control for Cloud Environments

- Access to cloud management consoles and APIs shall follow the least privilege principle, in accordance with the **[Access Control Policy](access_control_policy.md)**, through AWS IAM Identity Center (SSO from Google Workspace).
- Multi-factor authentication (MFA) is mandatory for all cloud console and administrative access; administrators use security keys.
- The AWS root user of each account shall not be used for day-to-day operations; it is protected with a security key, its credentials are held in a sealed Bitwarden vault, and any root sign-in triggers an alert.
- Access rights to cloud environments shall be reviewed **quarterly** and revoked promptly when no longer required.
- Long-lived access keys are not allowed for people. Workloads use IAM roles; CI/CD uses GitHub Actions OpenID Connect (OIDC) roles. No credentials are hardcoded in source code or configuration files.

---

## 7. Security Configuration and Hardening

- All cloud resources shall be deployed through **Infrastructure as Code (Terraform)**, reviewed in pull requests, in accordance with the **[Secure Development Policy](secure_development_policy.md)** and **[Change Management Policy](change_management_policy.md)**.
- **AWS Security Hub** continuously checks resources against the **CIS AWS Foundations Benchmark**; critical findings are fixed within 7 days.
- **S3 Block Public Access** is turned on at organisation level; no bucket may be public. Customer files are served only through time-limited signed URLs.
- Default credentials and unnecessary services shall be disabled before deployment.
- Network security controls (security groups, private subnets, no public database endpoints) shall be configured to restrict access to the minimum required.
- Configuration management shall ensure that cloud environments remain in their approved secure state (see **[Statement of Applicability](../statement_of_applicability.md)**, A.8.9).

---

## 8. Monitoring and Logging

- **AWS CloudTrail** (organisation trail), VPC Flow Logs and application logs shall be enabled for all accounts and **retained for at least 1 year in the Mumbai region**, which exceeds the 180-day retention in India required by the CERT-In Directions.
- **Amazon GuardDuty** is enabled in all accounts and regions in use. Alerts shall be configured for high-risk events, including unauthorised access attempts, root sign-in, changes to security configurations, and unusual data access patterns.
- Logs are stored in a separate log archive account with S3 Object Lock, so they are protected from tampering and are not accessible to the accounts they monitor.
- Monitoring requirements are defined in the **[Operations Security Policy](operations_security_policy.md)**.

---

## 9. Incident Management with Cloud Providers

- In the event of a security incident involving a cloud service, the CISO shall engage the cloud provider's security or incident response team as appropriate (for AWS, through an AWS Support case).
- Cloud provider incident notification clauses shall be reviewed during onboarding to ensure timely alerting obligations are defined.
- Cloud-related incidents are managed in accordance with the **[Incident Management Policy](incident_management_policy.md)** and **[Incident Response Plan](../incidents/incident_response_plan.md)**.

---

## 10. Exit Strategy and Portability

- Before onboarding a cloud provider, the CTO shall document an exit strategy covering data export, migration, and deletion procedures.
- For AWS, the platform uses widely supported technologies (containers, PostgreSQL, object storage) and Terraform, so it could be moved to another provider in India if needed.
- Cloud service agreements shall include provisions for data portability and secure deletion of Company data upon contract termination.
- Data deletion by the provider shall be confirmed in writing upon termination of the service.

---

## 11. Compliance
Non-compliance with this policy may result in disciplinary action, up to and including termination of employment or contracts.

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | CTO | ISMS Owner | Initial version |
| 1.1 | 2026-11-27 | CTO | ISMS Owner | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): AWS as the only infrastructure provider, shared responsibility explained, India-only data residency enforced by service control policy, IAM Identity Center and OIDC instead of access keys, Terraform, Security Hub CIS checks, organisation-wide S3 Block Public Access, 1-year log retention (exceeds CERT-In 180 days), GuardDuty, log archive account |
