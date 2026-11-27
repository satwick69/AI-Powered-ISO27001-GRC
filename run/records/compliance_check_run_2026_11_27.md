# Compliance Check Run — 27 November 2026

> **What is real and what is sample data.** This record reports a **real run** of the checks in this repository,
> performed on 2026-11-27 by the AI coding agent (Claude Code); the results were reported to Satvik Balla. The ISMS content the
> checks read is **Illustrative sample data — fictional organisation** (Vardhaka Pay). Technical checks that need
> real systems (AWS accounts, a real domain, security scanners) were **not run**, because Vardhaka Pay's systems do
> not exist.

| Field | Details |
|-------|---------|
| Date | 2026-11-27 |
| Run by | AI agent (Claude Code), following [AGENTS.md](../../AGENTS.md) and [SKILL.md](../../skills/operate-isms/SKILL.md) |
| Reviewed by | Results reported to Satvik Balla on 2026-11-27; not independently re-run by a person |
| Automated checks | `python scripts/validate.py --today 2026-11-27` — 22 checks: 22 passed, 0 failed |
| Agent-run checks | 55 check files in `checks/`, `iso42001/checks/`, `india/checks/` and `nis2/recyf/checks/` |
| Result | 33 passed, 1 failed, 18 not run (need real systems), 3 not applicable |

How each check was run: **Validator** = automated by `scripts/validate.py`; **Agent** = the agent read the documents the check names and evaluated the condition; **Not run** = the check needs a real system or tool.

---

## 1. ISO 27001 checks (`checks/`)

| Check | Type | Method | Result | Notes |
|-------|------|--------|--------|-------|
| a05_05_authorities_contact | Document | Agent | ✅ Pass | CERT-In help desk with real email and phone in the Authorities section |
| a05_06_special_interest_groups | Document | Agent + Validator | ✅ Pass | Every feed category has subscription details; latest threat intelligence entry 2026-11-03 |
| a05_07_credential_breach | Technical | Not run | — | Needs h8mail and real company email domains |
| a05_07_darkweb_exposure | Technical | Not run | — | Needs darkdump and real company identifiers |
| a05_09_asset_inventory | Document | Validator | ✅ Pass | All 27 assets reviewed within 12 months |
| a05_11_asset_return | Document | Agent | ✅ Pass | Equipment retrieval and asset register update are explicit offboarding steps |
| a05_12_data_classification | Document | Agent | ✅ Pass | Four TLP levels, each with storage, transmission and disposal rules |
| a05_18_access_review | Document | Validator | ✅ Pass | Last quarterly review 2026-10-12 (46 days ago) |
| a05_22_supplier_review | Document | Validator | ✅ Pass | No supplier has an overdue next review |
| a05_23_cloud_storage_exposure | Technical | Not run | — | Needs cloud_enum and real company names |
| a05_23_public_cloud_storage | Technical | Not run | — | Needs prowler and a real AWS account |
| a05_27_incident_lessons_learned | Document | Agent | ✅ Pass | All 3 closed incidents have lessons learned |
| a05_31_license_compliance | Technical | Not run | — | Needs trivy on the (fictional) application code |
| a05_35_independent_review | Document | Validator | ✅ Pass | Independent review on 2026-05-28, within 12 months |
| a05_36_policy_review | Document | Validator | ✅ Pass | Every policy and procedure reviewed within 12 months (git and Changelog dates) |
| a06_03_training_coverage | Document | Validator | ✅ Pass | Every session type delivered within its required frequency |
| a06_05_offboarding_obligations | Document | Agent | ✅ Pass | Written confidentiality reminder is an explicit offboarding step |
| a06_06_nda_onboarding | Document | Agent | ✅ Pass | Signing the NDA before any access is marked mandatory |
| a06_06_nda_template | Document | Agent | ✅ Pass | Confidentiality agreement template exists |
| a08_04_source_code_branch_protection | Technical | Not run | — | Needs the repository on GitHub with an organisation account; see note below |
| a08_04_source_code_privileged_access | Technical | Not run | — | Needs GitHub organisation admin access; see note below |
| a08_05_mfa_enforcement | Technical | Not run | — | Needs GitHub organisation access; see note below |
| a08_08_vulnerability_scan | Technical | Not run | — | Needs trivy and the (fictional) application code and images |
| a08_09_configuration | Technical | Not run | — | Needs trivy and the (fictional) Terraform code |
| a08_12_secret_scan | Technical | Not run | — | Needs gitleaks on the (fictional) application repositories |
| a08_13_backup_completion | Document | Validator | ✅ Pass | Every backup type restore-tested within its frequency |
| a08_15_logging | Document | Agent | ✅ Pass | Production, storage, protection and analysis of logs all addressed |
| a08_20_email_security | Technical | Not run | — | `vardhakapay.example` is a reserved, fictional domain |
| a08_20_http_security_headers | Technical | Not run | — | Fictional domain |
| a08_24_caa_records | Technical | Not run | — | Fictional domain |
| a08_24_tls_expiry | Technical | Not run | — | Fictional domain |
| a08_25_pipeline_security | Technical | Not run | — | Needs plumber and the (fictional) CI pipelines |
| a08_28_secure_coding | Technical | Not run | — | Needs semgrep and the (fictional) application code |
| clause_06_02_security_objectives | Document | Agent | ✅ Pass | Ten measurable objectives for FY 2026-27 |
| clause_07_05_documentation_links_integrity | Document | Validator | ✅ Pass | All relative links resolve |
| clause_08_02_risk_register_review | Document | Validator | ✅ Pass | Risk register reviewed within 12 months |
| clause_08_03_risk_treatment | Document | Validator | ✅ Pass | All cited controls resolve; every Risk-justified control is cited |
| clause_09_02_internal_audit | Document | Validator | ✅ Pass | Internal ISMS audit 2026-10-21 |
| clause_09_03_management_review | Document | Validator | ✅ Pass | Management review 2026-05-20, within 12 months |
| clause_10_02_overdue_actions | Document | Validator | ✅ Pass | 29 actions, none overdue |

**Note on the GitHub checks (a08_04, a08_05).** These would run against the GitHub repository that hosts the ISMS. This portfolio copy is hosted under a personal GitHub account, so a08_05 would fail by design ("organisational repositories must be hosted under an organisation that enforces MFA"). That reflects this portfolio's hosting, not the fictional company, so the checks were not run.

## 2. ISO 42001 checks (`iso42001/checks/`)

| Check | Type | Method | Result | Notes |
|-------|------|--------|--------|-------|
| aims_a02_04_policy_review | Document | Agent + Validator | ✅ Pass | Reviewed 2026-11-27 with owner (CTO) and approver (CEO); version history kept |
| aims_a05_03_impact_assessment_coverage | Document | Validator | ✅ Pass | AI-001, AI-002 and AI-003 have approved assessments |
| aims_a05_04_individual_and_group_impact | Document | Validator | ✅ Pass | Each assessment identifies affected parties and impacts |
| aims_a05_05_societal_impact | Document | Validator | ✅ Pass | Societal harm assessed in each assessment |
| aims_a08_03_external_reporting | Document | Agent + Validator | ✅ Pass | Reporting route recorded for both customer-facing systems; INC-2026-003 acknowledged in 25 minutes (limit 1 hour) |
| aims_a10_03_ai_supplier_review | Document | Agent | ✅ Pass | AWS and GitHub reviews record AI documentation and audit-rights terms (AWS no-training confirmation still open: ACT-013) |
| aims_clause_06_02_objectives | Document | Agent | ✅ Pass | Eight measurable AI objectives linked to AI risks and impact assessments |

## 3. India overlay checks (`india/checks/`)

| Check | Type | Method | Result | Notes |
|-------|------|--------|--------|-------|
| certin_06_hour_reporting | Document | Agent | ✅ Pass | INC-2026-001 reported after 3 hours, INC-2026-002 after 4 h 10 min |
| certin_log_retention | Technical | Not run | — | Needs the AWS CLI and real AWS accounts |
| certin_point_of_contact | Document | Agent | ✅ Pass | CISO named as Point of Contact; details sent 2026-04-20 |
| dpdp_breach_readiness | Document | Agent | ❌ **Fail** | The Data Protection Board's breach-intimation channel is still "to be confirmed" — no official channel has been published yet. Tracked as ACT-029 (due 2027-03-31, before the obligation starts on 13 May 2027) |
| dpdp_grievance_redressal | Document | Agent | ✅ Pass | Contact published; 30-day target within the 90-day maximum |

## 4. NIS 2 / ReCyF checks (`nis2/recyf/checks/`)

| Check | Result | Notes |
|-------|--------|-------|
| recyf_07_b_05_filtering_rule_review | Not applicable | Overlay not applicable (India-only operations). The equivalent ISO 27001 practice passes: filtering rules reviewed 2026-11-24 |
| recyf_10_a_06_account_review | Not applicable | Overlay not applicable |
| recyf_14_01_crisis_management | Not applicable | Overlay not applicable; crisis mode is defined in the incident response plan |

---

## 5. Conclusions

1. Every document check that can run on this repository passes, except **dpdp_breach_readiness**, which correctly shows an open regulatory dependency (ACT-029).
2. Eighteen technical checks need real infrastructure and were not run. In a real company they would run in CI or on a schedule with read-only credentials.
3. No new actions were needed; ACT-029 already covers the failing check.
