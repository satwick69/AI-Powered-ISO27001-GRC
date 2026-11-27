# Asset Disposal Log

> **Illustrative sample data — fictional organisation.** Entries are examples for the fictional company
> Vardhaka Pay; they do not record real disposals.

Append-only record of devices and physical media that were wiped for re-use or destroyed. One row per asset. Required by the [Disposal and Destruction Policy](../../policies/disposal_destruction_policy.md) and the [Data Retention and Disposal Policy](../../policies/data_retention_disposal_policy.md).

| Date | Asset ID | Description | Classification | Disposal method | Certificate | Performed by | Verified by |
|------|----------|-------------|----------------|-----------------|-------------|--------------|-------------|
| 2026-07-14 | LAP-0042 | MacBook Air (2021), returned by a leaver | TLP:AMBER | Jamf erase (FileVault key destroyed); re-issued | — (re-used) | IT Administrator | Security Engineer |
| 2026-09-22 | LAP-0017 | MacBook Pro (2019), battery failure | TLP:AMBER | Jamf erase, then certified e-waste recycler | EW-CERT-2026-0915 *(fictional)* | IT Administrator | Security Engineer |

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | 2026-11-27 | COO | ISMS Owner | Created for Vardhaka Pay: the log referred to by the disposal policies did not exist in the template (sample data) |
