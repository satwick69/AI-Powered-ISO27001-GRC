# Compliance Check Log

> Each row records a **real run** of the checks in this repository. The ISMS content those checks read is
> **Illustrative sample data — fictional organisation** (Vardhaka Pay).

Append-only record of compliance check runs (ISO 27001 Clause 9.1 — monitoring, measurement, analysis and evaluation). One row per run; details are in the linked record. Automated checks also run on every change in GitHub Actions (see [scripts/validate.py](../../scripts/validate.py)).

| Date | Scope | Run by | Passed | Failed | Not run | Not applicable | Record | Actions |
|------|-------|--------|--------|--------|---------|----------------|--------|---------|
| 2026-11-27 | All 55 agent-run checks and the 22 automated validator checks | AI agent (Claude Code); results reported to Satvik Balla | 33 | 1 (dpdp_breach_readiness) | 18 (need real systems) | 3 (NIS 2 overlay) | [Check run 2026-11-27](../records/compliance_check_run_2026_11_27.md) | ACT-029 (existing) |

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | 2026-11-27 | CISO | ISMS Owner | Created for Vardhaka Pay: log of compliance check runs; first run recorded |
| 1.1 | 2026-11-27 | CISO | ISMS Owner | Run-by entry corrected: results were reported to, not re-run by, Satvik Balla |
