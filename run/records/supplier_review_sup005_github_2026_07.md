# Supplier Security Review — SUP-005 GitHub (July 2026)

> **Illustrative sample data — fictional organisation.** A completed [Supplier Security Review Template](../../procedures/supplier_security_review_template.md)
> for the fictional company Vardhaka Pay. GitHub is a real company; statements about its services summarise its public
> documentation as understood for this example and must be re-checked in any real review.

## Supplier Information
| **Field** | **Details** |
|-----------|-------------|
| Supplier Name | GitHub (SUP-005) |
| Contact Person | GitHub Enterprise Support |
| Contact Email | Through the GitHub Support portal |
| Services Provided | Source code hosting, GitHub Actions CI/CD, Dependabot, secret scanning, GitHub Copilot Business (AI-003) |
| Contract Start Date | 2021-05-10 |
| Contract End Date | Annual renewal (May) |
| Supplier tier | Standard |
| Vardhaka Pay data shared (classification) | Source code (TLP:AMBER+STRICT); no customer data |

## Security Assessment
1. **Information security policies** — ☑ Yes.
2. **Compliance with standards** — ☑ Yes. ISO 27001 certificate and SOC 2 Type 2 report obtained from the GitHub trust portal on 2026-06-28.
3. **Data protection** — Source code is stored outside India. Approved by the DPO on 2026-07-01 because source code contains no personal data or payment data (secret scanning enforces no credentials). ☑ Encryption in transit and at rest.
4. **Access management** — ☑ Least privilege and ☑ MFA, enforced through organisation SSO.
5. **Incident response** — ☑ Security incident notification under the customer agreement.
6. **Audit and compliance** — Independent assurance reports instead of individual audits (accepted under the [Supplier Security Policy](../../policies/supplier_security_policy.md)).
7. **AI usage** — ☑ Yes: GitHub Copilot Business.
   - Is Vardhaka Pay data used to train or improve models? ☑ No — Copilot Business terms reviewed state that customer code and prompts are not used to train models.
   - AI system documentation provided? ☑ Yes — Copilot documentation and its data handling terms are filed with the AI systems register entry for AI-003.
   - AI-specific audit rights and notice of model changes? ☑ Covered by independent assurance reports and the product changelog; Copilot is limited to code suggestions and engineers review all code (branch protection).

## Assessment Summary
| **Category** | **Compliance Status** | **Notes** |
|--------------|-----------------------|-----------|
| Information Security Policies | ☑ Compliant | — |
| Compliance with Standards | ☑ Compliant | — |
| Data Protection | ☑ Compliant | Outside India approved for source code only |
| Access Management | ☑ Compliant | — |
| Incident Response | ☑ Compliant | — |
| Audit and Compliance | ☑ Compliant | — |
| AI Usage | ☑ Compliant | — |

## Approval
| **Role** | **Name** | **Signature** | **Date** |
|----------|----------|---------------|----------|
| Reviewer | Vikram Nair, CISO | *signed* | 2026-07-01 |

Next review: 2027-07-01 (see the [Suppliers Register](../registers/suppliers_register.md)).
