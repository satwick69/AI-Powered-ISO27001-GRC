# Onboarding and Offboarding Procedure

## 1. Purpose
This procedure defines the information security steps to be completed when an employee or contractor joins or leaves Vardhaka Pay, in alignment with **ISO 27001:2022 (Controls A.6.1 — Screening, A.6.2 — Terms and conditions of employment, A.6.5 — Responsibilities after termination or change of employment, A.6.6 — Confidentiality or non-disclosure agreements, and A.5.11 — Return of assets)**.

---

## 2. Scope
This procedure applies to all employees, interns, contractors, and third parties who are granted access to Company systems, data, or facilities. Each joiner and leaver has a Jira ticket in which every step below is ticked off.

---

## 3. Onboarding Checklist

The following steps shall be completed before or on the first day of employment.

### 3.1 Prior to Start Date

| Task | Responsible | Notes |
|------|-------------|-------|
| Conduct background verification with the candidate's consent (identity, education, previous employment; criminal record and credit checks for roles with access to payout data or production) | CPO | Through the approved verification supplier, in accordance with the [Human Resource Security Policy](../policies/human_resource_security_policy.md) |
| Issue and obtain signed Employment Contract | CPO | Shall include confidentiality obligations |
| **Mandatory:** Issue and obtain the signed Confidentiality / NDA Agreement **before any access is granted** | CPO | See [confidentiality_agreement_template.md](confidentiality_agreement_template.md) |
| Issue and obtain signed Acceptable Use Policy acknowledgement | CPO | See [acceptable_use_policy.md](../policies/acceptable_use_policy.md) |
| Give the employee privacy notice | CPO | Explains how employee personal data is processed (DPDP Act) |
| Create the Google Workspace account and add role-based groups | IT Administrator | Follow least privilege; approved by the manager in the Jira ticket |
| Prepare the MacBook through Jamf (FileVault, EDR, firewall, screen lock) and a FIDO2 security key for administrators | IT Administrator | Record the laptop against the employee in Jamf |
| Grant access to required systems only (no broad access by default) | IT Administrator / CTO | Production and payout-related access only after background verification is complete |

### 3.2 On First Day

| Task | Responsible | Notes |
|------|-------------|-------|
| Provide ISMS and security policy overview | ISMS Owner | Walk through key policies |
| Book onboarding security training (to be completed within 30 days) | CPO | See [employee_training_procedure.md](employee_training_procedure.md) |
| Set up MFA on the Google Workspace account (SSO covers other tools) | IT Administrator | Mandatory for all users |
| Introduce to incident reporting process | CISO | Slack `#security`, security on-call, never ask merchants for OTPs |
| Issue office access badge | COO | — |

---

## 4. Offboarding Checklist

The following steps shall be completed on or before the employee's last day.

### 4.1 On or Before Last Day

| Task | Responsible | Notes |
|------|-------------|-------|
| Suspend the Google Workspace account and sign out all sessions | IT Administrator | Removes SSO access to all connected tools; by end of last working day (immediately on dismissal) |
| Remove access to systems not connected to SSO (AWS root vault members, Bitwarden shared vaults, app store consoles) | IT Administrator / CTO | Within 24 hours |
| Revoke security keys, personal access tokens and API keys | CTO | Check GitHub and AWS for keys created by the user |
| Retrieve all Company-owned equipment (laptop, security key, access badge) | IT Administrator | Log return against the laptop in Jamf; unreturned laptops are locked and wiped remotely |
| Ensure secure wipe of returned devices | IT Administrator | In accordance with [disposal_destruction_policy.md](../policies/disposal_destruction_policy.md); recorded in the [Asset Disposal Log](../run/logs/asset_disposal_log.md) |
| Transfer ownership of files, repositories, and accounts | Manager | Ensure no critical knowledge is lost |
| Remind employee of ongoing confidentiality obligations | CPO | In writing, referencing the signed NDA and employment contract |
| Revoke physical access (office badge) | COO | — |
| Remove the work profile from personal phones | IT Administrator | Through MDM |

### 4.2 Within 5 Business Days of Departure

| Task | Responsible | Notes |
|------|-------------|-------|
| Confirm all access has been revoked | IT Administrator | Cross-check SSO apps, AWS, GitHub and Bitwarden against the leaver list |
| Update the [assets register](../run/registers/assets_register.md) and Jamf to reflect returned equipment | IT Administrator | — |
| Notify relevant third-party suppliers of access changes if applicable | COO | E.g., remove from the payment aggregator's merchant portal |
| Document offboarding completion in HR records and close the Jira ticket | CPO | — |

---

## 5. Role Changes
When an employee changes role internally, access rights shall be reviewed and updated to reflect the new role. Access associated with the previous role — system and application access, along with any MFA tokens and API keys issued for it — shall be revoked within 5 working days, and active sessions invalidated. Access for the new role shall be granted following least privilege, to the systems the new role requires and no others. The account itself is not disabled.

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | CPO | ISMS Owner | Initial version |
| 1.1 | 2026-11-27 | CPO | ISMS Owner | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): Jira-tracked checklists, consent-based role-proportionate background verification, NDA mandatory before access, employee privacy notice, Google Workspace SSO suspension, Jamf laptop and security key handling, non-SSO access removal within 24 hours, asset disposal log, 5-day role-change deadline |
