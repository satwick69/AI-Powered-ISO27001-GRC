# Disaster Recovery Plan (DRP)

## 1. Purpose
This **Disaster Recovery Plan (DRP)** ensures the rapid restoration of Vardhaka Pay's IT systems and data in the event of a disruption. It aligns with **ISO 27001:2022 (Controls A.5.30 — ICT readiness for business continuity, and A.8.14 — Redundancy of information processing facilities)** and the **[Business Continuity and Disaster Recovery Policy](../policies/business_continuity_policy.md)**.

---

## 2. Scope
This plan applies to:
- All IT systems, including:
  - The Vardhaka Pay platform (AWS-hosted web application, APIs and background workers).
  - Customer data and databases (RDS PostgreSQL, S3).
  - Internal tools and communication systems (SaaS — recovered by their providers).
- All employees and contractors responsible for IT operations.

---

## 3. Backup Procedures
See [Backup Procedure](backup_procedure.md) for backup schedules, storage, retention, and validation.

---

## 4. Recovery Procedures
### 4.1 Activation
- The CTO declares an IT disruption and activates the DRP when the Mumbai region (or a critical service in it) is expected to be unavailable for longer than 2 hours, or data is lost or corrupted.
- Notify the SRE and security teams via Slack `#it-disaster-recovery` and the on-call pager.

### 4.2 Execution — Regional Failover to Hyderabad
1. **Assess the Situation**: Identify the cause and scope (AWS Health Dashboard, monitoring); confirm with AWS Support.
2. **Decide**: The CTO decides to fail over; the CEO is informed. Failover is a manual decision because it may lose up to 15 minutes of data.
3. **Rebuild infrastructure**: Apply the Terraform "dr" configuration in ap-south-2 (Hyderabad): network, ECS services, secrets and KMS keys (multi-region keys).
4. **Restore data**: Restore the latest database snapshot copy in Hyderabad (or the cross-region read replica, once introduced) and point S3 traffic to the replicated buckets.
5. **Switch traffic**: Change the Route 53 DNS records for the web application and APIs to the Hyderabad load balancer.
6. **Validate Systems**: Run the smoke tests, check payment webhooks from the payment aggregator are arriving, and reconcile payments received during the outage.
7. **Communicate**: Update merchants and partners as described in the [Business Continuity Plan](business_continuity_plan.md).

### 4.3 Execution — Data Corruption or Deletion
1. Stop the process causing damage (disable the job or user).
2. Use point-in-time recovery to restore the database to a new instance just before the damage.
3. Compare and copy back the affected data after validation, as described in the [Backup Procedure](backup_procedure.md).

### 4.4 Deactivation
- The CTO declares the end of the disruption and plans the return to Mumbai.
- Conduct a post-incident review and update the DRP as needed.

---

## 5. Alternate Processing Sites
- **Primary Cloud Region**: AWS ap-south-1 (Mumbai), across three Availability Zones.
- **Secondary Cloud Region**: AWS ap-south-2 (Hyderabad) — both regions are in India, so data stays in India during a failover.
- **Colocation**: None.

---

## 6. Failover and Redundancy Mechanisms
### 6.1 Vardhaka Pay Platform
- **Redundancy**: ECS services run in at least two Availability Zones behind an application load balancer.
- **Failover**: Regional failover to Hyderabad by rebuilding from Terraform (target 4 hours for *Vardhaka Collect*).

### 6.2 Customer Data
- **Redundancy**: RDS Multi-AZ with synchronous standby inside Mumbai (automatic failover in minutes).
- **Failover**: Daily snapshot copies and S3 cross-region replication to Hyderabad. The 15-minute RPO is met within Mumbai; a regional failover from snapshots may lose up to 24 hours of database changes, so a cross-region read replica is being considered after the first DR test (ACT-009).

---

## 7. Testing
- An end-to-end failover test to Hyderabad is planned for Q4 FY 2026-27 (ACT-009); results will be recorded in the [Backup Restore Test Log](../run/logs/backup_restore_test_log.md) and the [Audit Log](../run/logs/audit_log.md).

---

## 8. Contact Lists
See [Emergency Contacts Register](../run/registers/emergency_contacts_register.md).

---

## 9. Appendices
### Appendix A: System Diagrams
- **Network Architecture**: See the architecture overview in `docs/` (Mumbai multi-AZ production; Hyderabad recovery site).
- **Data Flow**: Database snapshots and S3 objects replicate from Mumbai to Hyderabad.

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | CTO | ISMS Owner | Initial version |
| 1.1 | 2026-11-27 | CTO | ISMS Owner | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): AWS Paris/Frankfurt replaced by Mumbai/Hyderabad (data stays in India), activation trigger, step-by-step regional failover with Terraform and Route 53, data corruption recovery, honest RPO statement for regional failover, planned DR test (ACT-009) |
