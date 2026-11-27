# Operations Security Policy

## 1. Purpose
This policy ensures the secure operation of Vardhaka Pay's information systems and processes in alignment with **ISO 27001:2022 (Controls A.8.6, A.8.7, A.8.8, A.8.13, A.8.15, A.8.16, A.8.17 and A.8.19)**, which cover capacity management, protection against malware, vulnerability management, backups, logging, monitoring, clock synchronisation, and software installation. It also implements the logging and clock requirements of the **CERT-In Directions of 28 April 2022**.

## 2. Scope
This policy applies to all employees, contractors, and third parties responsible for the operation and maintenance of the Company's information systems: the AWS environment, SaaS tools, the office network and Company laptops.

## 3. Policy Statements
### 3.1 Change Management
- All changes to information systems shall be documented, reviewed, tested, and approved before implementation, as defined in the [Change Management Policy](change_management_policy.md).
- Emergency changes shall be reviewed and approved retrospectively within 2 working days.

### 3.2 Backup and Recovery
- Production databases are backed up continuously (point-in-time recovery, recovery point objective 15 minutes) and by daily snapshots; restores are tested **quarterly**, as defined in the [Backup Procedure](../procedures/backup_procedure.md).
- Backups are encrypted and copied to the Hyderabad region.

### 3.3 Logging and Monitoring
Logging covers four dimensions:
- **Production**: Logs shall be enabled for all ICT systems — AWS CloudTrail, VPC Flow Logs, load balancer and WAF logs, application and audit logs (including admin panel views of merchant data), Google Workspace, GitHub and Slack audit logs, and endpoint security events.
- **Storage**: Logs are centralised in a dedicated log archive AWS account in the **Mumbai region** and retained for **at least 1 year** — more than the rolling 180 days within Indian jurisdiction required by the CERT-In Directions, and in line with Rule 8(3) of the DPDP Rules. Each log records time and time zone.
- **Protection**: Logs are write-once (S3 Object Lock), encrypted with KMS, and cannot be changed or deleted by the accounts or administrators they record. Access to logs is limited to the security team.
- **Analysis**: Amazon GuardDuty and alert rules watch the logs for suspicious activity (for example, failed or unusual logins, root sign-in, privilege changes, bulk data access, disabled logging). High-severity alerts page the security on-call 24×7; other alerts are reviewed every working day. Logs can be provided to CERT-In promptly when an incident is reported or when CERT-In orders it.

### 3.4 Malware Protection
- An endpoint protection (EDR) agent, deployed and kept up to date through Jamf, runs on every Company laptop; alerts go to the security team.
- Container images are scanned for vulnerabilities and malware in the CI pipeline and in Amazon ECR before deployment; GuardDuty runtime monitoring watches running workloads.
- Email attachments and links are scanned by Google Workspace's protections.

### 3.5 Clock Synchronisation
- All ICT systems shall synchronise their clocks with time sources that do not deviate from those of the **National Informatics Centre (NIC) or National Physical Laboratory (NPL)**, as required by direction (i) of the CERT-In Directions.
- Laptops and office network equipment use the NIC and NPL NTP servers. AWS workloads use the Amazon Time Sync Service; a scheduled check compares it with the NIC/NPL time servers and alerts if the difference exceeds 1 second.
- A consistent and authoritative time source shall be configured across all environments (development, staging, production), and logs record the time zone.
- Clock synchronisation shall be monitored; significant drift shall be alerted and corrected promptly.
- Accurate timestamps are essential for log integrity, incident investigation, the 6-hour CERT-In reporting deadline, and audit trail reliability.

### 3.6 Patch and Vulnerability Management
- Vulnerabilities are fixed within these deadlines, as detailed in the [Patch Management Procedure](../procedures/patch_management_procedure.md):

| Severity | Internet-facing systems | Internal systems and laptops |
|----------|------------------------|------------------------------|
| Critical, or listed in CISA KEV / a CERT-In advisory as actively exploited | 7 days | 14 days |
| High | 30 days | 30 days |
| Medium | 90 days | 90 days |

- End-of-life software shall not be used in production.

### 3.7 Capacity Management
- AWS services scale automatically; CPU, memory, database connections and queue lengths are monitored with alerts at 80% of limits.
- Capacity is reviewed every quarter and before peak periods (month-end and GST filing deadlines, when invoice and payment volumes rise).

### 3.8 Software Installation
- Software on laptops is installed only from the Jamf Self Service catalogue or with IT Administrator approval.
- Software on production systems is deployed only through the CI/CD pipeline from reviewed code; manual installation on production is not allowed.

## 4. Compliance
Non-compliance with this policy may result in disciplinary action, up to and including termination of employment or contracts.

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | CTO | ISMS Owner | Initial version |
| 1.1 | TBD | CTO | ISMS Owner | Add clock synchronisation section (A.8.17) |
| 1.2 | 2026-11-27 | CTO | ISMS Owner | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): logging across production, storage, protection and analysis with 1-year retention in India (CERT-In, DPDP Rule 8(3)); NIC/NPL clock synchronisation per CERT-In direction (i); EDR and container scanning; severity-based patch deadlines; capacity management for GST peaks; software installation rules |
