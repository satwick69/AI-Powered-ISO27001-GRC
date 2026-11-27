# Backup Restore Test Log

> **Illustrative sample data — fictional organisation.** Entries are examples for the fictional company
> Vardhaka Pay; they do not record real tests.

This log records all manual backup restoration tests. One row per test. See [Backup Procedure](../../procedures/backup_procedure.md) for the backup types and the test frequency required for each.

| Date | Backup tested | Outcome | Findings | Performed by |
|------|--------------|---------|----------|--------------|
| 2026-03-18 | Production database | Pass | Restored snapshot of 2026-03-17 into the isolated restore account in 2 h 50 min; row counts and checksums matched | SRE lead |
| 2026-05-15 | Google Workspace | Pass | Restored a deleted shared Drive folder and a mailbox item from Google Vault | IT Administrator |
| 2026-06-19 | Production database | Partial | Restore succeeded but took 5 h 10 min, above the 4-hour RTO, because indexes were rebuilt one at a time | SRE lead; raised ACT-023 |
| 2026-06-19 | Customer files (S3) | Pass | Restored 500 sampled objects from previous versions in the Hyderabad replica | SRE lead |
| 2026-07-05 | Source code | Pass | Cloned 3 repositories from the S3 mirror and built them successfully | Engineering Manager, Platform |
| 2026-09-22 | Production database | Pass | Point-in-time restore to 2026-09-22 10:00 IST in 2 h 35 min after parallel index rebuild (ACT-023 closed) | SRE lead |
| 2026-09-22 | Customer files (S3) | Pass | Restored 500 sampled objects; checksums matched | SRE lead |

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | CTO | ISMS Owner | Initial version |
| 1.1 | 2026-11-27 | CTO | ISMS Owner | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): restore tests for each backup type, including a partial result and its corrective action (sample data) |
