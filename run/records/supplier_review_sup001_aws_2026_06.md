# Supplier Security Review — SUP-001 Amazon Web Services (June 2026)

> **Illustrative sample data — fictional organisation.** A completed [Supplier Security Review Template](../../procedures/supplier_security_review_template.md)
> for the fictional company Vardhaka Pay. AWS is a real company; statements about its services summarise its public
> documentation as understood for this example and must be re-checked in any real review.

## Supplier Information
| **Field** | **Details** |
|-----------|-------------|
| Supplier Name | Amazon Web Services (SUP-001) |
| Contact Person | AWS Support (Business plan) and account team |
| Contact Email | Through the AWS Support Center |
| Services Provided | Cloud hosting (ECS, RDS, S3, KMS, CloudTrail, GuardDuty) in Mumbai and Hyderabad; Amazon Bedrock for the Invoice Data Extractor (AI-002) |
| Contract Start Date | 2021-06-01 (AWS Customer Agreement) |
| Contract End Date | Ongoing |
| Supplier tier | Critical |
| Vardhaka Pay data shared (classification) | All production data, up to TLP:RED (encrypted with Vardhaka Pay's KMS keys) |

## Security Assessment
1. **Information security policies** — ☑ Yes. Documented in AWS Artifact reports.
2. **Compliance with standards** — ☑ Yes. ISO 27001 certificate and SOC 2 Type 2 report downloaded from AWS Artifact on 2026-06-12; the reports cover the services used.
3. **Data protection** — Data stored and processed in **India** (ap-south-1, ap-south-2); an AWS Organizations policy blocks other regions. AWS acts as a Data Processor under the AWS Data Processing Addendum. ☑ Encryption at rest (KMS) and in transit.
4. **Access management** — ☑ Least privilege and ☑ MFA, managed by Vardhaka Pay through IAM Identity Center.
5. **Incident response** — ☑ Yes. AWS notifies affected customers of security incidents under its Data Processing Addendum; operational events through the AWS Health Dashboard. ☑ Logs for CERT-In requests are produced by Vardhaka Pay's own CloudTrail and application logs.
6. **Audit and compliance** — AWS does not allow individual customer audits; it provides independent assurance reports (ISO 27001, SOC 2) through AWS Artifact, which the [Supplier Security Policy](../../policies/supplier_security_policy.md) accepts for hyperscale providers.
7. **AI usage** — ☑ Yes: Amazon Bedrock is used to run a third-party LLM for invoice extraction.
   - Is Vardhaka Pay data used to train or improve models? ☑ No — according to the Bedrock documentation reviewed, prompts and outputs are not used to train models and are not shared with the model providers. Contractual confirmation tracked in ACT-013.
   - AI system documentation provided? ☑ Yes — the model provider's model card and Bedrock service documentation are kept with the [AI System Technical Documentation](../../iso42001/procedures/ai_system_technical_documentation_template.md) for AI-002.
   - AI-specific audit rights and notice of model changes? ☑ Covered by independent assurance reports that include Amazon Bedrock, and by model versioning: Vardhaka Pay pins a model version and changes it only through its own change process.

## Assessment Summary
| **Category** | **Compliance Status** | **Notes** |
|--------------|-----------------------|-----------|
| Information Security Policies | ☑ Compliant | — |
| Compliance with Standards | ☑ Compliant | Reports current until their next issue date |
| Data Protection | ☑ Compliant | India regions only |
| Access Management | ☑ Compliant | Customer responsibility |
| Incident Response | ☑ Compliant | — |
| Audit and Compliance | ☑ Compliant | Assurance reports instead of on-site audit |
| AI Usage | ☑ Partial | Written confirmation of no-training and retention terms pending (ACT-013) |

## Approval
| **Role** | **Name** | **Signature** | **Date** |
|----------|----------|---------------|----------|
| Reviewer | Vikram Nair, CISO | *signed* | 2026-06-15 |
| Approver (Critical supplier) | Meera Kulkarni, COO | *signed* | 2026-06-15 |

Next review: 2027-06-15 (see the [Suppliers Register](../registers/suppliers_register.md)).
