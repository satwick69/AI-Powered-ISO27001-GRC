# Patch Management Procedure

## 1. Purpose
This procedure ensures the timely and secure application of security patches and fixes to all Vardhaka Pay systems, in alignment with the **[Operations Security Policy](../policies/operations_security_policy.md)** and **ISO 27001:2022 Control A.8.8 — Management of technical vulnerabilities**.

## 2. Scope
This procedure applies to all systems, including:
- Container images and application dependencies (the main "servers" — there are no long-lived servers).
- AWS managed services (RDS engine versions, ECS platform versions).
- Company MacBooks and work apps on phones.
- Office network devices (firewall, Wi-Fi).
- Mobile apps published to the app stores.

## 3. Patch Management Process
### 3.1 Identification
- Monitor advisories from the [Security Feeds Register](../run/registers/security_feeds_register.md): CERT-In advisories, CISA KEV, AWS Security Bulletins and GitHub advisories.
- Automated scanning: Dependabot and Trivy in CI for dependencies and images, Amazon ECR / Inspector for running images, AWS Security Hub for AWS configuration, and Jamf for macOS versions.

### 3.2 Prioritization
Deadlines are counted from when the fix is available. Severity uses the scanner's CVSS rating, raised to **Critical** if the vulnerability is in CISA KEV or a CERT-In advisory says it is actively exploited.

| **Severity**       | **Definition**                                                                 | **Internet-facing systems** | **Internal systems and laptops** |
|--------------------|-------------------------------------------------------------------------------|-----------------------------|----------------------------------|
| Critical           | Exploitable vulnerabilities with severe impact (e.g., remote code execution), or actively exploited | Within 7 days | Within 14 days |
| High               | Vulnerabilities with significant impact (e.g., privilege escalation).         | Within 30 days | Within 30 days |
| Medium/Low         | Vulnerabilities with limited impact.                                          | Within 90 days | Within 90 days |

These deadlines measure ISMS objective O6 (at least 95% of critical vulnerabilities on internet-facing systems fixed within 7 days) in the [ISMS Policy](../policies/isms_policy.md).

### 3.3 Testing
- Dependency and image updates go through the normal CI pipeline (tests, security scans) and staging, as for any code change.
- Validate system functionality and performance post-patch.

### 3.4 Deployment
- Containers are rebuilt and redeployed automatically through the CI/CD pipeline; Dependabot opens update pull requests.
- AWS managed service updates are applied in their maintenance windows (Sunday 01:00–04:00 IST), outside payment peaks.
- Jamf enforces macOS updates with a deadline and forced restart.

### 3.5 Verification
- Scanners re-run after deployment; a vulnerability is closed only when the scanner no longer finds it.
- Open vulnerabilities and their age are reported monthly to the CTO and quarterly to the Steering Committee.

## 4. Emergency Patches
- Critical, actively exploited vulnerabilities on internet-facing systems are patched under the emergency route of the [Change Management Policy](../policies/change_management_policy.md), approved by the CTO or CISO, at any time.
- Emergency patches shall be documented and reviewed retrospectively.

## 5. Exceptions
- If a deadline cannot be met, the owner records a risk in the [Risk Register](../risks/risks_register.md) with a compensating control (for example, a WAF rule) and a new date, approved by the CTO.

## 6. Compliance
Non-compliance with this procedure may result in disciplinary action, up to and including termination of employment or contracts.

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | CTO | ISMS Owner | Initial version |
| 1.1 | 2026-11-27 | CTO | ISMS Owner | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): container-based scope, CERT-In and CISA KEV as escalation sources, named scanners (Dependabot, Trivy, Inspector, Security Hub, Jamf), deadlines split for internet-facing and internal systems and linked to ISMS objective O6, maintenance windows outside payment peaks, exceptions as risks |
