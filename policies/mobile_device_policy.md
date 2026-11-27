# Mobile Device and Teleworking Policy

## 1. Purpose
This policy establishes guidelines for the secure use of **mobile devices** and **teleworking** at Vardhaka Pay to protect information assets and ensure compliance with **ISO 27001:2022 (Controls A.8.1 — User endpoint devices, A.6.7 — Remote working, and A.7.9 — Security of assets off-premises)**.

---

## 2. Scope
This policy applies to:
- All employees, contractors, and third-party suppliers.
- All devices used to access Company systems or data: Company MacBooks and personal smartphones used for work apps.
- All teleworking arrangements, including working from home under the Company's hybrid model.

---

## 3. Policy Statements
### 3.1 Company Laptops
- **Managed devices only**: Company data is accessed only from Company MacBooks enrolled in **Jamf**. Google Workspace context-aware access blocks unmanaged computers.
- **Device Encryption**: FileVault full-disk encryption is enforced by Jamf; the recovery key is escrowed in Jamf.
- **Authentication**: Devices shall be protected with a strong password and Touch ID, with automatic screen lock (see the [Clear Desk Policy](clear_desk_policy.md)).
- **Endpoint protection**: the EDR agent and macOS firewall must stay enabled.
- **Software Updates**: macOS and browser security updates shall be installed within **14 days** of release (within 7 days for actively exploited vulnerabilities); Jamf enforces deadlines and reports non-compliant devices.
- **Lost or Stolen Devices**: Report to the IT Administrator or Slack `#security` **immediately**; the device is locked and wiped remotely through Jamf, and a police report is filed for theft.
- **Prohibited Actions**:
  - Disabling MDM, FileVault, the firewall or EDR.
  - Installing software outside the Jamf Self Service catalogue without approval.
  - Letting family members or others use the Company laptop.

### 3.2 Personal Smartphones (BYOD)
- Personal smartphones may be used **only** for Slack, Google Workspace (Gmail, Calendar, Drive) and MFA apps.
- **Registration**: Phones must be enrolled through **Android Work Profile** or **iOS User Enrollment**, which keeps Company apps and data in a separate, managed container. The Company cannot see or wipe personal data.
- **Requirements**: a supported OS version, screen lock, and no rooting or jailbreaking (checked at enrolment and continuously).
- **Company Rights**: The Company may remove the work container and Company data if the phone is lost, stolen, or the person leaves.
- Customer data shall not be downloaded or screenshotted on personal phones, and the internal admin panel and AWS console are not available on phones.

### 3.3 Teleworking Security
- **Secure Connection**: All Company services are reached through SSO with MFA over encrypted connections; no VPN is needed. Home Wi-Fi must use WPA2 or WPA3 with a non-default password.
- **Public places**: Public Wi-Fi may be used because all traffic is encrypted, but customer data must not be viewed where others can see the screen (privacy screens are provided to Customer Success staff).
- **Work Environment**: Ensure a private workspace for calls involving customer data; lock the screen when stepping away.
- **Data Protection**: Store data only in Company systems (Google Drive, GitHub, the product); never on personal computers or USB drives.
- **Printing**: Do not print customer data at home.
- **Travel**: Keep laptops in hand luggage and never leave them unattended in vehicles.

### 3.4 Monitoring and Compliance
- Jamf reports each laptop's encryption, update and security status; non-compliant laptops lose access to Company data until fixed.
- Non-compliance with this policy may result in revocation of mobile device or teleworking privileges.

---

## 4. Compliance
Non-compliance with this policy may result in disciplinary action, up to and including termination of employment or contracts.

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | CTO | ISMS Owner | Initial version |
| 1.1 | 2026-11-27 | CTO | ISMS Owner | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): Jamf-managed MacBooks only, FileVault and EDR, 14-day update deadline aligned with operations security, BYOD limited to work profiles for Slack and Google, VPN replaced by SSO with managed devices, public-place and travel rules, compliance-based access |
