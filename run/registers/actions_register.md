# Action Register

> **Illustrative sample data — fictional organisation.** Actions, owners, dates and statuses are realistic
> examples for the fictional company Vardhaka Pay; they do not record real work.

Tracks open ISMS actions from any source: risk treatment, management reviews, audits, nonconformities. One row per action. Update rows in place as status changes.

Sources: `Risk treatment` | `Management review` | `Internal audit` | `Nonconformity` | `Incident` | `Other`

Statuses: `Open` | `In progress` | `Closed`

| Action ID | Source | Description | Owner | Due date | Status | Notes |
|-----------|--------|-------------|-------|----------|--------|-------|
| ACT-001 | Risk treatment | Add device binding, login rate limiting and anomaly alerts to merchant login | CTO | 2027-01-31 | In progress | VP-RISK-001 |
| ACT-002 | Risk treatment | Require two-person verification and a 24-hour cooling period for payout bank account changes, with an alert to the merchant | COO | 2026-12-31 | In progress | VP-RISK-002 |
| ACT-003 | Risk treatment | Turn on S3 Block Public Access for the whole AWS organisation and continuous configuration checks (AWS Config) | CTO | 2026-12-15 | In progress | VP-RISK-003 |
| ACT-004 | Risk treatment | Add dynamic application security testing of public APIs to CI and commission an external penetration test | CTO | 2027-02-28 | Open | VP-RISK-004 |
| ACT-005 | Risk treatment | Issue phishing-resistant security keys to all administrators of Google Workspace, AWS and GitHub | CISO | 2027-01-31 | Open | VP-RISK-005 |
| ACT-006 | Risk treatment | Prepare pre-filled CERT-In and Data Protection Board report templates, set up a 24×7 on-call rota and run a reporting drill | CISO | 2027-01-15 | In progress | VP-RISK-006 |
| ACT-007 | Risk treatment | Set log retention to at least 1 year in the Mumbai region with S3 Object Lock, and enforce NTP time sync | CISO | 2026-12-31 | In progress | VP-RISK-007 |
| ACT-008 | Risk treatment | Add specific incident-notification and audit clauses to the payment aggregator contract; evaluate a second aggregator | COO | 2027-03-31 | Open | VP-RISK-008 |
| ACT-009 | Risk treatment | Run an end-to-end disaster recovery test from Mumbai to Hyderabad | CTO | 2027-03-31 | Open | VP-RISK-009 |
| ACT-010 | Risk treatment | Copy database backups to a separate AWS backup account with a locked backup vault | CTO | 2027-01-31 | Open | VP-RISK-010 |
| ACT-011 | Risk treatment | Enable GitHub secret scanning with push protection and gitleaks in CI on all repositories | CTO | 2026-10-31 | Closed | VP-RISK-011. Closed 2026-10-20 |
| ACT-012 | Risk treatment | Add dependency scanning that blocks critical vulnerabilities, pin lockfiles and produce an SBOM per release | CTO | 2027-01-31 | In progress | VP-RISK-012 |
| ACT-013 | Risk treatment | Confirm the LLM provider's no-training, no-retention and India-processing terms; redact bank account numbers before sending invoices | Head of Data & AI | 2026-12-31 | In progress | VP-RISK-013 |
| ACT-014 | Risk treatment | Add a user confirmation screen and confidence thresholds for extracted invoice fields; start monthly accuracy sampling | Head of Data & AI | 2027-01-31 | In progress | VP-RISK-014 |
| ACT-015 | Risk treatment | Validate LLM output against a strict schema and build a prompt-injection test suite | Head of Data & AI | 2027-02-28 | Open | VP-RISK-015 |
| ACT-016 | Risk treatment | Verify full-disk encryption and remote wipe on 100% of laptops through MDM | CISO | 2026-12-15 | In progress | VP-RISK-016 |
| ACT-017 | Risk treatment | Train the Security Engineer as CISO deputy and move security runbooks into git | ISMS Owner | 2027-03-31 | In progress | VP-RISK-017 |
| ACT-018 | Risk treatment | Buy cyber insurance covering incident response, notification and liability costs | COO | 2027-03-31 | Open | VP-RISK-019 |
| ACT-019 | Risk treatment | Automate deletion of closed merchant accounts' personal data according to the retention schedule | DPO | 2027-03-31 | Open | VP-RISK-020 |
| ACT-020 | Other | Apply TLP classification labels to Google Drive documents using Drive labels, starting with Finance, Legal and Customer Success | CISO | 2027-02-28 | Open | Gap found in the SoA assessment (A.5.13) |
| ACT-021 | Other | Turn on Google Workspace data loss prevention rules for PAN, Aadhaar and bank account numbers in email and Drive sharing | CISO | 2027-03-31 | Open | Gap found in the SoA assessment (A.8.12) |
| ACT-022 | Other | Complete the rollout of DNS-based web filtering to all laptops through Jamf | IT Administrator | 2026-12-31 | In progress | Gap found in the SoA assessment (A.8.23) |
| ACT-023 | Other | Rebuild database indexes in parallel during restores so a full restore meets the 4-hour RTO | CTO | 2026-08-31 | Closed | From the restore test of 2026-06-19; closed 2026-09-22 after a successful re-test |
| ACT-024 | Internal audit | Write the access review scope (all systems, including Bitwarden shared vaults) into the review checklist and verify it in the January 2027 review | CTO | 2027-01-19 | In progress | Minor nonconformity IA-2026-01 in the [internal audit](../records/internal_audit_2026_10.md) |
| ACT-025 | Management review | Commission an independent internal ISMS audit for FY 2026-27 | ISMS Owner | 2026-10-31 | Closed | Decided at the [management review](../records/management_review_2026_05.md); audit held 2026-10-19 to 21 |
| ACT-026 | Incident | Send new-device login alerts to merchants' registered email address | CTO | 2026-09-15 | Closed | From [INC-2026-002](../records/inc_2026_002_merchant_account_takeover.md); released 2026-09-12 |
| ACT-027 | Internal audit | Automate ISMS consistency checks (links, SoA–risk alignment, evidence dates) so they run on every change | CISO | 2026-12-31 | Closed | Observation IA-2026-03 in the [internal audit](../records/internal_audit_2026_10.md). Closed 2026-11-27: [scripts/validate.py](../../scripts/validate.py) runs 22 checks in GitHub Actions on every change |
| ACT-028 | Other | Complete the AI system technical documentation for AI-002 using the ISO 42001 technical documentation template | Head of Data & AI | 2027-01-31 | Open | Gap found in the ISO 42001 SoA assessment (A.6.2.7) |
| ACT-029 | Other | Confirm the Data Protection Board's breach-intimation channel, check the privacy notice against the final DPDP Rules, and have Indian counsel review the India overlay | DPO | 2027-03-31 | Open | Open items in the [India overlay](../../india/statement_of_applicability_india.md); due before the DPDP obligations start on 13 May 2027 |

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | ISMS Owner | CEO | Initial version |
| 1.1 | 2026-11-27 | ISMS Owner | CEO | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): status values defined; 19 risk treatment actions from the FY 2026-27 risk assessment added (sample data) |
| 1.2 | 2026-11-27 | ISMS Owner | CEO | Three actions added from the SoA gap assessment (ACT-020 to ACT-022) |
| 1.3 | 2026-11-27 | ISMS Owner | CEO | Actions from the restore test, internal audit, management review and incidents added (ACT-023 to ACT-027); the template's example action removed together with the template's example incident |
| 1.4 | 2026-11-27 | ISMS Owner | CEO | ACT-028 added from the ISO 42001 SoA assessment |
| 1.5 | 2026-11-27 | ISMS Owner | CEO | ACT-029 added from the India regulatory overlay |
| 1.6 | 2026-11-27 | ISMS Owner | CEO | ACT-027 closed: automated validation in place |
