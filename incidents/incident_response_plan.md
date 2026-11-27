# Incident Response Plan

## 📌 **Purpose**
This Incident Response Plan (IRP) outlines how Vardhaka Pay detects, responds to, and recovers from security incidents. The goal is to minimize the impact of incidents on merchants, their customers, the Company's operations, data, and reputation, and to meet Indian reporting deadlines — in particular **CERT-In within 6 hours**.

---

## 🎯 **Scope**
Scope is defined in the [Incident Management Policy](../policies/incident_management_policy.md).

---

## 🔐 **Roles and Responsibilities**

Roles and responsibilities are defined in the [Incident Management Policy](../policies/incident_management_policy.md). During a High or Critical incident these roles are assigned at the start:

| Incident role | Default holder | Duties |
|---------------|----------------|--------|
| Incident commander | CISO (deputy: Security Engineer) | Runs the response, decides on containment, keeps the timeline |
| Technical lead | CTO or SRE on-call | Investigation and fixes |
| Regulatory lead | DPO | CERT-In content check, Data Protection Board and Data Principal notifications |
| Communications lead | Head of Customer Success | Merchant updates, status page; CEO approves public statements |
| Scribe | Any engineer | Records actions and times in the incident Slack channel |

---

## 🚨 **Incident Severity**

Incident severity levels (Low / Medium / High / Critical) are defined in the [Incident Management Policy](../policies/incident_management_policy.md). The CISO assigns a severity level upon initial assessment and can change it as facts emerge.

---

## 📅 **Incident Response Process**

### 1. **Preparation**
- Conduct regular security awareness training for employees.
- Maintain an up-to-date inventory of systems and data (the [Assets Register](../run/registers/assets_register.md)).
- Keep the pre-filled CERT-In and Data Protection Board report drafts and the [Emergency Contacts Register](../run/registers/emergency_contacts_register.md) current (ACT-006).
- Keep logs for at least 1 year in India so that investigations and CERT-In requests can be answered.
- Test this plan annually through a tabletop exercise that includes a CERT-In reporting drill.

### 2. **Detection and Reporting**
- Alerts (GuardDuty, application monitoring, fraud rules) page the security on-call 24×7. Employees report in Slack `#security`; outsiders email `security@vardhakapay.example`.
- The on-call acknowledges within **1 hour**, opens an entry in the [Incidents Log](incidents_log.md), and creates a dedicated Slack channel `#inc-YYYYMMDD-short-name`.
- **The CERT-In clock starts when the incident is noticed.** The incident commander records this time in the incident report.

### 3. **Assessment and Notification Decision (within the first 2 hours)**
1. Assign severity and impact (confidentiality, integrity, availability, regulatory).
2. Check whether the incident is a type listed in Annexure I of the CERT-In Directions. If yes, **report to CERT-In within 6 hours of noticing it** (email `incident@cert-in.org.in`, phone 1800-11-4949), even if the investigation is not finished; send updates later.
3. With the DPO, decide whether there is a **personal data breach**. If yes, start the Data Protection Board and Data Principal notifications as set out in the Incident Management Policy.
4. Decide whether the payment aggregator, partner bank, affected merchants or the police must be informed.

### 4. **Containment**
- **Short-term containment**: Isolate affected systems to prevent further damage (for example, revoke sessions and keys, block IPs in AWS WAF, disable a compromised account, pause payouts for affected merchants with the COO's approval).
- **Long-term containment**: Implement measures to eradicate the incident and restore systems.
- Preserve evidence before changing systems: snapshot affected volumes, export relevant logs to the restricted evidence bucket.

### 5. **Eradication**
- Identify the root cause of the incident.
- Remove malware, unauthorized access, or other threats from affected systems; rotate any secrets that may have been exposed.
- Patch vulnerabilities to prevent recurrence.

### 6. **Recovery**
- Restore affected systems from clean backups or rebuild from infrastructure-as-code.
- Monitor systems for signs of recurrence.
- Update security controls to prevent similar incidents.

### 7. **Post-Incident Review**
Post-incident reviews are conducted in accordance with the [Incident Management Policy](../policies/incident_management_policy.md). The incident report is completed using the [Incident Report Template](incident_report_template.md); the lessons learned field in the Incidents Log must be filled before an incident is closed.

---

## 📒 **Playbooks**

| Scenario | First steps |
|----------|-------------|
| **Merchant account takeover / fraudulent payout change** | Lock the merchant account, freeze pending payouts, revert the bank account change, contact the merchant on their verified number, inform the payment aggregator, advise the merchant to report on the 1930 helpline; check for other affected accounts |
| **Personal data breach** (e.g., exposed bucket, data sent to wrong merchant) | Stop the exposure, find out what data and how many people, preserve access logs, DPO starts DPDP notifications, CERT-In report if it is a data breach or data leak |
| **Compromised staff account** | Suspend the Google Workspace account, revoke sessions and keys, review audit logs for actions taken, check for persistence (OAuth apps, mail forwarding rules) |
| **Ransomware or destructive attack** | Isolate affected accounts and workloads, protect backups, activate the [Disaster Recovery Plan](../procedures/disaster_recovery_plan.md), CERT-In report |
| **DDoS** | Enable stricter AWS WAF rate limits, engage AWS Support, keep merchants informed through the status page |
| **AI incident** (harmful or wrong output at scale, prompt injection, data leakage to the model provider) | Switch the AI feature off with its feature flag, keep prompts and outputs as evidence, Head of Data & AI assesses impact, follow the [AI Management System Policy](../iso42001/policies/aims_policy.md); attacks on AI/ML systems are a CERT-In reportable type |
| **Supplier incident** (payment aggregator, AWS, SaaS) | Get facts from the supplier, assess our own exposure, apply the notifications above if our data or service is affected |

---

## 🚩 **Crisis Management**
A Critical incident, or any incident that stops payments for more than 4 hours, is escalated to **crisis mode**: the CEO joins, the [Business Continuity Plan](../procedures/business_continuity_plan.md) is activated, and the Steering Committee meets at least twice a day until the crisis ends.

---

## 📞 **Communication Plan**

### 1. **Internal Communication**
- The incident commander updates the leadership team in `#inc-…` and by phone for Critical incidents.
- Employees will be informed of incidents that affect their work or data.

### 2. **External Communication**
- The communications lead manages merchant notifications and the status page; the CEO approves any public or media statement.
- The DPO ensures all regulatory and Data Principal communications meet legal requirements.
- Nothing is said publicly about attribution or root cause until the investigation supports it.

---

## 📅 **Review and Updates**
This plan will be reviewed and updated annually or after any High or Critical incident.

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | CISO | ISMS Owner | Initial version |
| 1.1 | 2026-11-27 | CISO | ISMS Owner | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): incident roles, 24×7 detection and 1-hour acknowledgement, assessment step with the CERT-In 6-hour clock and Annexure I check, DPDP breach decision, evidence preservation, fintech and AI playbooks, crisis mode linked to the BCP, communication roles |
