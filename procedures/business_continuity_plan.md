# Business Continuity Plan (BCP)

## 1. Purpose
This **Business Continuity Plan (BCP)** ensures the resilience of Vardhaka Pay by outlining procedures to maintain critical operations — above all, merchants' ability to collect payments — during disruptions. It aligns with **ISO 27001:2022 (Controls A.5.29 and A.5.30)** and the **[Business Continuity and Disaster Recovery Policy](../policies/business_continuity_policy.md)**.

---

## 2. Scope
This plan applies to:
- All employees, contractors, and third-party suppliers.
- Critical business processes, with the recovery objectives set in the Business Continuity Policy:
  - Payment collection (*Vardhaka Collect*) — RTO 4 hours, RPO 15 minutes.
  - Invoicing (*Vardhaka Invoice*) — RTO 8 hours.
  - Customer support — RTO 8 hours.
  - AI insights (*Vardhaka Insights*) — RTO 48 hours.
  - Internal communication.
- All locations where business operations are conducted.

---

## 3. Communication Protocols
### 3.1 Internal Communication
- **Primary Channel**: Slack `#business-continuity`.
- **Secondary Channel**: Google Chat space "Business Continuity" and email to `business-continuity@vardhakapay.example`.
- **Emergency Contact**: COO (see the [Emergency Contacts Register](../run/registers/emergency_contacts_register.md)); phone tree run by team leads.

### 3.2 External Communication
- **Merchants**: Status page (`status.vardhakapay.example`), in-app banner, and email/SMS for incidents affecting them. Customer Success publishes the first update within 30 minutes of activation.
- **Payment partners**: The partner payment aggregator and partner bank are informed through the contacts in the Emergency Contacts Register, as required by contract.
- **Regulators**: If the disruption is caused by a cyber incident, the [Incident Management Policy](../policies/incident_management_policy.md) notification rules apply (CERT-In within 6 hours).
- **Media**: Statements approved by the CEO.

---

## 4. Critical Operations and Recovery Strategies

| Scenario | Effect | Strategy | Owner |
|----------|--------|----------|-------|
| Bengaluru office unusable (flooding, power cut, building closure) | Staff cannot reach the office | Everyone works from home on managed laptops; no system depends on the office | COO |
| AWS Mumbai Availability Zone failure | Partial capacity loss | Automatic: services and database run in multiple zones | CTO |
| AWS Mumbai region outage | Platform down | Rebuild in Hyderabad following the [Disaster Recovery Plan](disaster_recovery_plan.md) | CTO |
| Partner payment aggregator outage | New payments cannot be collected | Show merchants a clear message; queue payment-link creation; payment status syncs when the partner recovers. Second aggregator under evaluation (ACT-008) | COO |
| SMS provider outage | OTP login fails | Fall back to email OTP for existing verified merchants | CTO |
| Slack outage | Internal chat down | Use Google Chat and Meet | IT Administrator |
| Key person unavailable (for example, the CISO) | Decisions delayed | Named deputies in the [Roles and Responsibilities Policy](../policies/roles_and_responsibilities_policy.md) | ISMS Owner |
| Ransomware or major cyber incident | Systems or data unavailable | Incident Response Plan, then restore from protected backups | CISO / CTO |

### 4.1 Customer Support
- **RTO**: 8 hours.
- **Procedures**:
  - Support agents can work from home with the support tool and Slack.
  - If the support tool is down, use a shared support mailbox and a temporary tracking sheet; merge back later.
  - Communicate delays via the status page.

### 4.2 Information Security During Disruption
- MFA, encryption, logging and change approval stay in force. Emergency access, if needed, uses the sealed break-glass accounts and is reviewed afterwards.

---

## 5. Recovery Procedures
### 5.1 Activation
- The COO (or the CTO for technology disruptions) declares a disruption and activates the BCP when a critical process is likely to exceed half of its RTO.
- Notify all employees via Slack and email.

### 5.2 Execution
1. **Assess the Situation**: Determine the scope and impact of the disruption.
2. **Activate Recovery Teams**: Assign roles and responsibilities (incident commander, communications lead, technical lead).
3. **Implement Recovery Strategies**: Follow the strategies in Section 4.
4. **Communicate**: Update merchants, partners and staff at least every hour while a payment-affecting disruption lasts.
5. **Monitor**: Track recovery efforts and adjust as needed.

### 5.3 Deactivation
- The COO declares the end of the disruption.
- Conduct a post-incident review within 5 business days and update the BCP as needed.

---

## 6. Testing
- A tabletop exercise of one scenario in Section 4 is held every year; the results are recorded in the [Audit Log](../run/logs/audit_log.md) and improvements in the [Actions Register](../run/registers/actions_register.md).

---

## 7. Contact Lists
See [Emergency Contacts Register](../run/registers/emergency_contacts_register.md).

---

## 8. Appendices
### Appendix A: Backup and Recovery Procedures
See [Backup Procedure](backup_procedure.md).

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | COO | ISMS Owner | Initial version |
| 1.1 | 2026-11-27 | COO | ISMS Owner | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): placeholder company domain, French phone numbers, Datadog, Zendesk and Teams replaced; RTOs aligned with the BC policy; scenario table (office flooding, AWS zone and region outage, payment aggregator and SMS outages, key person, ransomware); partner and regulator communication; activation trigger; annual tabletop test |
