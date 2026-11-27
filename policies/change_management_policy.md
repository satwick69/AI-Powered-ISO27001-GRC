# Change Management Policy

## 1. Purpose
This policy establishes a structured approach to managing changes to Vardhaka Pay's information systems, processes, and services. The goal is to minimize disruption, ensure security, and maintain compliance with **ISO 27001:2022 (Clause 6.3 — Planning of changes, and Control A.8.32 — Change management)**. Vardhaka Pay releases software several times a day, so this policy uses the GitHub pull request as the change record instead of separate paperwork.

---

## 2. Scope
This policy applies to:
- All employees, contractors, and third-party suppliers.
- All changes to information systems, including:
  - Application code and mobile app releases.
  - Infrastructure as code (Terraform) and cloud configuration.
  - AI models, prompts and model providers.
  - Software updates and patches.
  - Network configuration changes.
  - Process or procedural changes.
  - Third-party service modifications (for example, a new payment aggregator API version).
  - Changes to the management systems (ISMS, AIMS, QMS), their processes and their scope.

---

## 3. Policy Statements
### 3.1 Change Request
- Every change to code, infrastructure or AI configuration is made through a **GitHub pull request (PR)**, linked to a Jira ticket. The PR is the change request and its record.
- The PR description includes:
  - Description of the change.
  - Justification and expected benefits.
  - Risk and security impact (a checklist question: does this change authentication, payments, personal data, or AI behaviour?).
  - Rollback plan (usually "revert the PR" or "turn off the feature flag").
  - Testing done.
- Changes to SaaS settings and processes use a Jira change ticket with the same fields.

### 3.2 Change Classification
Changes are classified as follows:
| **Classification** | **Definition**                                                                 | **Approval Required**               |
|--------------------|-------------------------------------------------------------------------------|-------------------------------------|
| Standard          | Low-risk, routine changes with passing automated tests (e.g., most code changes, dependency patches). | One peer review in GitHub (not the author) |
| Significant       | Changes to authentication, payment flows, payout accounts, encryption, personal data handling, network rules, AI models or prompts, or production database schemas. | Two reviews, including one from the CTO, a senior engineer or the Security Engineer; announced in `#releases` |
| Emergency         | Urgent fixes for incidents or actively exploited vulnerabilities.                | One reviewer (can be after deployment) + CISO informed; retrospective review within 2 working days |

### 3.3 Change Review
- **Branch protection** on every production repository enforces at least one approving review that is not the author, passing CI checks, and no direct pushes to the main branch.
- A weekly **architecture and change review** (engineering managers, CTO, Security Engineer) looks at upcoming significant changes and recent emergency changes.

### 3.4 Testing and Validation
- All changes shall be **tested** automatically in CI (unit tests, integration tests, SAST, secret and dependency scanning) and in the staging environment before production.
- Testing shall validate:
  - Functionality.
  - Security.
  - Performance (load tests for changes to payment and reconciliation paths).

### 3.5 Deployment
- Deployments are automated through GitHub Actions. Risky features are released behind **feature flags**, first to a small share of merchants.
- Significant changes to payment flows are not deployed during the last two working days of a month or on GST filing deadline days, when payment volumes peak, unless they are emergency changes.

### 3.6 Rollback Plan
- Every deployment can be rolled back to the previous version in one step; database migrations must be backward compatible.
- Rollback is tested as part of the staging deployment.

### 3.7 Post-Implementation Review
- Failed changes, rollbacks and changes that caused an incident are reviewed in a blameless post-incident review, and lessons are added to the [Actions Register](../run/registers/actions_register.md).

### 3.8 Documentation
- All changes shall be documented and the record retained. GitHub keeps:
  - Change details (the PR and its commits).
  - Approval status (reviews).
  - Deployment status (GitHub Actions runs).
  - Rollback status (revert PRs).

### 3.9 Changes to the Management Systems
- Changes to the ISMS, AIMS and QMS themselves, and to their processes and scope, shall be planned before they are made, with their purpose, consequences, resources and responsibilities stated.
- Such changes shall be approved by top management and documented as described under Documentation.
- Adding anything to the scope, or a substantial modification of anything in scope, shall trigger a review of the management systems.

---

## 4. Compliance
Non-compliance with this policy may result in disciplinary action, up to and including termination of employment or contracts.

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | CTO | ISMS Owner | Initial version |
| 1.1 | 2026-11-27 | CTO | ISMS Owner | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): GitHub pull requests as change records, Standard / Significant / Emergency classes, branch protection, weekly change review instead of a CAB, feature flags, payment peak freeze, rollback and post-incident review; management system changes section kept |
