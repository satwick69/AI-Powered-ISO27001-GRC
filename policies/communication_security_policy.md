# Communication Security Policy

## 1. Purpose
This policy ensures the secure transmission of information across networks and the protection of Vardhaka Pay's information systems from interception or tampering, in alignment with **ISO 27001:2022 (Controls A.5.14 — Information transfer, and A.8.20 – A.8.23)**, which cover network security, security of network services, network segregation, and web filtering.

## 2. Scope
This policy applies to all employees, contractors, and third parties who transmit or receive information on behalf of the Company, and to the AWS networks, the office network and Company laptops.

## 3. Policy Statements
### 3.1 Network Security
- All network traffic shall be encrypted using TLS 1.2 or higher, including traffic inside AWS.
- **AWS networks** are segregated: public load balancers and the web application firewall (AWS WAF) in public subnets; application containers and databases in private subnets with no direct internet access; production, staging and development in separate AWS accounts.
- Security groups allow only the ports and sources each service needs. Databases accept connections only from the application's security group.
- AWS Shield Standard and AWS WAF managed rules (including rate limiting on login and OTP endpoints) protect public endpoints.
- **Office Wi-Fi** uses WPA3-Enterprise with individual credentials; guests use a separate, isolated network. The office network gives no special access to Company systems — all access is through SSO and MFA, as defined in the [Access Control Policy](access_control_policy.md).

### 3.2 Filtering Rule Review
- **Review frequency: every 6 months.** Filtering rules — AWS security groups and network ACLs, AWS WAF rules, and the office firewall — are reviewed every 6 months by the Security Engineer and approved by the CTO, and after any major architecture change.
- Unused or overly broad rules (for example, `0.0.0.0/0` on non-public ports) are removed. AWS Config flags overly broad rules continuously.
- Each review is recorded in the [Audit Log](../run/logs/audit_log.md) with `Audit type` = "Filtering rule review".

### 3.3 Email Security
- Company email (Google Workspace) uses SPF, DKIM and DMARC with a `reject` policy, to stop attackers sending email that pretends to come from Vardhaka Pay.
- Phishing and spam filters are enabled for all accounts; suspicious emails are reported with the "Report phishing" button.
- Customer personal data shall not be sent as email attachments; use access-controlled links. TLP:RED information is never sent by email.

### 3.4 Messages to Customers
- SMS messages to merchants are sent only from Vardhaka Pay's registered sender IDs and templates through the SMS supplier.
- Messages never contain full bank account numbers and never ask for OTPs, PINs or passwords.

### 3.5 Voice and Video Communications
- Video calls use Google Meet with Company accounts; meetings with external parties use waiting rooms.
- Conference call links shall not be shared publicly.

### 3.6 Web Filtering
- Laptops use DNS-based filtering (managed through Jamf) that blocks known malicious, phishing and newly registered domains.

### 3.7 Third-Party Communications
- Third parties shall comply with the Company's communication security requirements.
- Data shared with third parties shall be encrypted, protected by contractual agreements, and limited to what they need. API connections with the payment aggregator use mutual TLS, request signing and IP allow-listing.

## 4. Compliance
Non-compliance with this policy may result in disciplinary action, up to and including termination of employment or contracts.


---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | CTO | ISMS Owner | Initial version |
| 1.1 | 2026-11-27 | CTO | ISMS Owner | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): AWS network segregation, WAF and rate limiting, VPN replaced by SSO-based access, 6-monthly filtering rule review recorded in the audit log, SPF/DKIM/DMARC, rules for SMS to customers, DNS web filtering, secured partner API connections |
