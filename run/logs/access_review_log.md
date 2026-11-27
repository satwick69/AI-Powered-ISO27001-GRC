# Access Rights Review Log

> **Illustrative sample data — fictional organisation.** Entries are examples for the fictional company
> Vardhaka Pay; they do not record real reviews.

This log records all periodic user access reviews. One row per review cycle. Reviews are required **quarterly** by the [Access Control Policy](../../policies/access_control_policy.md).

| Date | Scope | Accounts reviewed | Findings | Actions raised | Reviewed by |
|------|-------|------------------|----------|----------------|-------------|
| 2026-04-14 | Q4 FY 2025-26: Google Workspace, AWS IAM Identity Center, GitHub, admin panel | 97 user accounts, 6 service accounts | 2 accounts of leavers still active in the admin panel (not connected to SSO); 1 engineer with unneeded production access | Removed the same day; admin panel moved to SSO (closed) | CTO, Security Engineer |
| 2026-07-13 | Q1 FY 2026-27: Google Workspace, AWS IAM Identity Center, GitHub, admin panel | 101 user accounts, 6 service accounts | No orphaned accounts; 3 Customer Success agents with the payout-approver role they no longer needed | Roles removed within 1 day | CTO, Security Engineer |
| 2026-10-12 | Q2 FY 2026-27: Google Workspace, AWS IAM Identity Center, GitHub, admin panel, Bitwarden shared vaults | 104 user accounts, 7 service accounts, 14 shared vaults | No orphaned accounts; 2 shared vaults with former team members | Vault membership corrected; Bitwarden now part of every review (ACT-024) | CTO, Security Engineer |

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | CTO | CEO | Initial version |
| 1.1 | 2026-11-27 | CTO | CEO | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): three quarterly reviews added (sample data) |
