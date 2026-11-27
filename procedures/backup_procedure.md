# Backup Procedure

## 1. Purpose
This procedure implements the backup requirements defined in the [Operations Security Policy](../policies/operations_security_policy.md), [Business Continuity Policy](../policies/business_continuity_policy.md), and [Data Retention and Disposal Policy](../policies/data_retention_disposal_policy.md), in support of **ISO 27001:2022 Control A.8.13 — Information backup**.

## 2. Scope
This procedure applies to all critical data and systems of Vardhaka Pay, including:
- The production PostgreSQL database (AWS RDS).
- Customer files in Amazon S3 (uploaded invoices, generated invoice PDFs).
- Source code and infrastructure-as-code (GitHub).
- Google Workspace data (email and Drive).

## 3. Backup Schedule

The **Backup type** names below are the ones used in the [Backup Restore Test Log](../run/logs/backup_restore_test_log.md).

| **Backup type** | **Method** | **Frequency** | **Retention Period** | **Copy outside Mumbai** | **Restore test frequency** |
|-----------------|-----------|---------------|----------------------|-------------------------|----------------------------|
| Production database | RDS automated backups with point-in-time recovery, plus AWS Backup daily snapshots | Continuous (RPO 15 minutes) + daily | 35 days | Daily snapshot copied to Hyderabad | **Quarterly** |
| Customer files (S3) | S3 versioning + cross-region replication | Continuous | Previous versions 35 days | Replicated to Hyderabad | **Quarterly** |
| Source code | GitHub, plus a daily mirror of all repositories to an S3 bucket | Daily | 35 days | Stored in Hyderabad | **Every 6 months** |
| Google Workspace | Google Vault retention rules for Gmail and Drive | Continuous | 1 year | Managed by Google | **Annually** |

Backups contain personal data and are therefore encrypted with AWS KMS and kept no longer than the retention in the [Data Retention and Disposal Policy](../policies/data_retention_disposal_policy.md).

## 4. Backup Process
### 4.1 Database Backups
- RDS automated backups run continuously and allow restore to any point in the last 35 days.
- AWS Backup takes a daily snapshot at 02:00 IST and copies it to the Hyderabad region.

### 4.2 Protection of Backups
- All backups are encrypted with AWS KMS customer-managed keys.
- Backup copies are being moved to a separate AWS backup account with a locked vault, so that a compromised production administrator cannot delete them (ACT-010).
- Only the CTO and the SRE lead can start a restore to production.

### 4.3 Offsite Backups
- The Hyderabad region holds the offsite copy for all AWS backups and serves as the disaster recovery site (see the [Disaster Recovery Plan](disaster_recovery_plan.md)).

## 5. Backup Validation
- **Automated Checks**: AWS Backup job failures and missing snapshots raise alerts to the SRE on-call every day.
- **Manual Tests**: Restore tests are performed at the frequency in Section 3 for each backup type. A database restore test restores the latest snapshot into an isolated account, checks row counts and checksums on key tables, and measures how long the restore took against the 4-hour RTO. Results are recorded in the [Backup Restore Test Log](../run/logs/backup_restore_test_log.md).
- **Documentation**: Failed tests become actions in the [Actions Register](../run/registers/actions_register.md).

## 6. Recovery Procedure
1. Identify the data/system to recover and the point in time to restore to.
2. Get approval from the CTO (or the incident commander during an incident).
3. Restore to a new, isolated instance first and validate integrity.
4. Switch the application to the restored instance and monitor for issues.
5. Record the restore in the incident report or change record.

## 7. Compliance
Non-compliance with this procedure may result in disciplinary action, up to and including termination of employment or contracts.

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | CTO | ISMS Owner | Initial version |
| 1.1 | 2026-11-27 | CTO | ISMS Owner | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): named backup types with methods on AWS RDS, S3, GitHub mirror and Google Vault; 15-minute RPO; 35-day retention; Hyderabad offsite copies; restore test frequency per backup type; restore test steps measured against the RTO; separate backup account (ACT-010) |
