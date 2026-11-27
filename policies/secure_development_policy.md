# Secure Development Policy

## 1. Purpose
This policy establishes requirements for integrating security throughout Vardhaka Pay's software development lifecycle. It ensures that security is addressed by design, not as an afterthought, in alignment with **ISO 27001:2022 (Controls A.8.4 and A.8.25–A.8.33)**.

---

## 2. Scope
This policy applies to:
- All employees, contractors, and third parties involved in the design, development, testing, or maintenance of software and systems.
- All software developed internally, including:
  - Customer-facing web and mobile applications and public APIs.
  - The internal admin panel, tools and automation scripts.
  - Infrastructure-as-code (Terraform) and CI/CD pipelines.
  - AI features (prompts, model integration, output handling), which also follow the [Secure AI Development Policy](../iso42001/policies/secure_ai_development_policy.md).

---

## 3. Policy Statements

### 3.1 Security by Design
- Security requirements shall be defined and documented during the planning phase of any new system or feature, using **OWASP ASVS Level 2** as the baseline for web and API features.
- Threat modelling shall be conducted for new systems and significant changes (as defined in the [Change Management Policy](change_management_policy.md)), especially anything touching payments, payout accounts, authentication or AI.
- Privacy-by-design principles shall be applied to all systems handling personal data: collect the minimum, mask by default, and set retention when the data is first stored.

### 3.2 Secure Coding Standards
- Developers shall follow established secure coding guidelines, including the **OWASP Top 10** for web applications, the **OWASP API Security Top 10**, and the **OWASP Top 10 for LLM Applications** for AI features.
- The following practices are mandatory:
  - Input validation and output encoding to prevent injection attacks.
  - Parameterised queries for all database interactions.
  - Authentication and authorisation enforced at every layer, including checks that a merchant can only see their own data.
  - Idempotency keys and server-side amount checks on all payment and payout APIs.
  - Secrets (API keys, credentials, tokens) shall never be hardcoded in source code or committed to version control.
  - LLM output is treated as untrusted input: validated against a strict schema and never executed.

### 3.3 Dependency and Third-Party Component Management
- All third-party libraries and dependencies shall be scanned for known vulnerabilities in CI (Trivy and Dependabot); builds fail on critical vulnerabilities.
- Dependencies are pinned with lockfiles; outdated or end-of-life components shall not be used in production.
- A software bill of materials (SBOM) shall be produced for every production release.
- Open-source licences are checked in CI; licences that conflict with the Company's use are blocked.

### 3.4 Access to Source Code and Code Review
- Source code is held in the Company's GitHub organisation, which enforces SSO and MFA; access follows least privilege, and write access to production repositories is limited to engineers.
- All code changes shall undergo peer review before merging into the main branch (enforced by branch protection).
- Security-relevant changes (e.g., authentication, authorisation, cryptography, payments, personal data handling, AI prompts) require review by a senior engineer or the Security Engineer.

### 3.5 Security Testing
- Static Application Security Testing (SAST, using Semgrep) and secret scanning (GitHub secret scanning with push protection, and gitleaks) shall run on every pull request.
- Dynamic Application Security Testing (DAST) of the public APIs shall run against staging before major releases (being introduced — ACT-004).
- Penetration testing by an independent tester shall be conducted **annually** or after significant architectural changes.
- AI features are tested against prompt injection before release (ACT-015).

### 3.6 Secure Deployment and Environments
- All deployments shall go through the change management process as defined in the **[Change Management Policy](change_management_policy.md)**.
- Production, staging and development are separate AWS accounts. Developers have no standing access to production data.
- **Test data**: production personal data shall not be used in development or staging. Test environments use generated or masked data.
- Infrastructure-as-code shall be scanned for security misconfigurations (Trivy) before deployment.
- CI/CD pipelines use short-lived OIDC credentials, pinned third-party actions and protected deployment environments.

### 3.7 Vulnerability Remediation
- Critical and high-severity vulnerabilities identified during testing shall be remediated before release.
- Vulnerabilities found in production follow the deadlines in the [Operations Security Policy](operations_security_policy.md) (critical on internet-facing systems: 7 days; high: 30 days; medium: 90 days).
- Accepted risks shall be documented in the [Risk Register](../risks/risks_register.md) and approved by the CTO.

### 3.8 Outsourced Development
- Contractors and agencies who write code follow this policy, work in Company GitHub repositories under the same review rules, and sign a confidentiality agreement.

---

## 4. Compliance
Non-compliance with this policy may result in disciplinary action, up to and including termination of employment or contracts.

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | CTO | ISMS Owner | Initial version |
| 1.1 | 2026-11-27 | CTO | ISMS Owner | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): OWASP ASVS, API and LLM Top 10, payment API safeguards, named CI tools (Semgrep, gitleaks, Trivy, Dependabot), source code access, AI prompt-injection testing, separate AWS accounts and test data rules, severity deadlines aligned with operations security, outsourced development |
