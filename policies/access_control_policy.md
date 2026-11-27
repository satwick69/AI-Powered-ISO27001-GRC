# Access Control Policy

## 1. **Purpose**
This **Access Control Policy** defines the requirements for managing access to Vardhaka Pay's information assets. It ensures that access is **granted, modified, and revoked** in accordance with the **principle of least privilege**, in alignment with **ISO 27001:2022 (Controls A.5.15 – A.5.18, A.8.2 – A.8.5)**, which cover identity management, authentication, access rights, and privileged access.

---

## 2. **Scope**
This policy applies to:
- All employees, contractors, interns and third-party suppliers.
- Customers (merchants) who sign in to Vardhaka Pay products (Section 3.8).
- All information assets, including:
  - Systems (AWS, Google Workspace, GitHub, Slack, Jira, the internal admin panel, endpoints).
  - Data (merchant data, payout bank accounts, invoice and payment data, company data, source code).
  - Physical assets (laptops, the Bengaluru office).

---

## 3. **Policy Statements**

### 3.1 **Access Control Principles**
- Access to information assets shall be **granted based on business need** and **least privilege**, using role-based groups rather than individual permissions.
- **Google Workspace is the single identity provider.** All SaaS tools and AWS are accessed through single sign-on (SSO) where the tool supports it.
- Access rights shall be **reviewed quarterly** and revoked when no longer needed.
- **Multi-Factor Authentication (MFA)** is required for **every staff account** on every system. Administrators of Google Workspace, AWS and GitHub shall use **phishing-resistant MFA (FIDO2 security keys)**.

### 3.2 **User Access Management**
- **User Registration**: All users shall be **formally registered** before access is granted, following the [Onboarding and Offboarding Procedure](../procedures/onboarding_offboarding_procedure.md). Registration shall include:
  - A Jira access request approved by the user's manager (the requester cannot approve their own request).
  - A unique user ID (no shared accounts; service accounts have a named owner).
  - Assignment of appropriate role-based groups.
- **User De-Registration**: The Google Workspace account shall be suspended **on the last working day** (or immediately on dismissal), which removes SSO access to all connected tools. Accounts not connected to SSO are removed within 24 hours.
- **Privileged Access**: Privileged access shall be:
  - Approved by the **CTO** (or the **CISO** for the CTO's own access).
  - **Time-limited**: production administrator access in AWS is requested through AWS IAM Identity Center for a maximum of 8 hours.
  - Monitored and logged (AWS CloudTrail, Google Workspace audit logs, GitHub audit log).
  - Reviewed **quarterly**.

### 3.3 **Authentication**
- **Passwords** (where SSO is not possible):
  - Minimum length: **12 characters**; passphrases are encouraged.
  - Generated and stored in **Bitwarden**; never reused across systems.
  - Changed **immediately if compromise is suspected**. Routine forced expiry is not used, because it leads to weaker passwords; breached-password checks are used instead.
  - Passwords shall **not be shared** or written down.
- **MFA**:
  - MFA shall be enabled for all staff accounts.
  - Allowed MFA methods: **FIDO2 security keys** (required for administrators), passkeys, or authenticator apps (TOTP). SMS codes are not allowed for staff accounts.

### 3.4 **Access Review**
- Access rights shall be **reviewed quarterly** by asset owners for Google Workspace, AWS, GitHub, the admin panel and Bitwarden.
- Reviews shall be **documented** in the [Access Review Log](../run/logs/access_review_log.md) and retained for **at least 1 year**.
- Unnecessary or excessive access shall be **revoked within 2 working days** of the review.

### 3.5 **Third-Party Access**
- Third-party access shall be **approved by the CTO**, time-limited, and **documented in contracts**.
- Third parties shall comply with this policy and the **[Supplier Security Policy](supplier_security_policy.md)**.
- Access shall be **revoked immediately** upon contract termination.

### 3.6 **Remote Access**
- There is no corporate VPN. Remote access to Company systems is through **SSO with MFA from a Company-managed device**; Google Workspace context-aware access blocks unmanaged devices from Company data.
- Access to production servers is through AWS Systems Manager Session Manager (no open SSH ports); sessions are **logged**.

### 3.7 **Physical Access**
- Physical access to the Bengaluru office is by personal badge; badge records are kept for 90 days.
- Physical security of AWS data centres is AWS's responsibility (see the [Cloud Security Policy](cloud_security_policy.md)).

### 3.8 **Customer (Merchant) Access**
- Merchants sign in with their mobile number and a one-time password, plus device binding; new devices and payout account changes require additional verification.
- Login attempts are rate-limited and unusual logins trigger alerts (see VP-RISK-001 in the [Risk Register](../risks/risks_register.md)).

### 3.9 **Internal Admin Panel**
- Customer Success staff use the internal admin panel to help merchants. Access is role-based, all views of merchant data are logged, and bank account details are masked by default.
- Payout bank account changes need a second person to approve them (see the [Roles and Responsibilities Policy](roles_and_responsibilities_policy.md), Segregation of Duties).

---

## 4. **Compliance**
- Non-compliance with this policy may result in **disciplinary action**, up to and including termination.
- Access rights may be **revoked** for non-compliance.

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | CTO | ISMS Owner | Initial version |
| 1.1 | 2026-11-27 | CTO | ISMS Owner | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): Google Workspace SSO, MFA for all staff and security keys for administrators, time-limited AWS privileged access, password rules without forced rotation, VPN replaced by managed-device SSO, merchant authentication, admin panel controls |
