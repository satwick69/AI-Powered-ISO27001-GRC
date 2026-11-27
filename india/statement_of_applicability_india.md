# Statement of Applicability — India Regulatory Overlay (CERT-In Directions and DPDP Act)

> **Fictional organisation.** This overlay was created for the fictional company Vardhaka Pay. The legal
> requirements are real and are summarised in plain English with their sources, but **this is not legal advice**.
> A qualified Indian lawyer should confirm the mapping before it is relied on.

## 1. Introduction

This overlay lists the Indian legal requirements that apply to Vardhaka Pay's information security and personal data handling, and shows where each one is met in the ISMS. Like the other overlays, it adds only the India-specific delta and links back to ISO 27001 documents instead of copying them.

**Verification levels** — every requirement states where it was checked:

| Level | Meaning |
|-------|---------|
| **Official text** | Read in the official document: the CERT-In Directions of 28 April 2022, CERT-In's official FAQ (May 2022) and extension notice (27 June 2022) from [cert-in.org.in](https://www.cert-in.org.in/Directions70B.jsp); the Digital Personal Data Protection Act, 2023 as published in the Gazette of India (copy hosted by PRS Legislative Research) |
| **Secondary** | Checked against reputable secondary sources that agree with each other — Khaitan & Co, *ERGO: Digital Personal Data Protection Rules* (15 November 2025), DSCI and other law-firm summaries — because the official gazette text of the DPDP Rules, 2025 could not be retrieved in this project |
| **Not verified** | Stated from general knowledge; marked for checking by counsel |

The **Status** column uses the values of the [ISO 27001 Statement of Applicability](../statement_of_applicability.md). Checks for this overlay are in [checks/](checks/).

---

## 2. CERT-In Directions under section 70B(6) of the IT Act, 2000 (28 April 2022)

The Directions apply to "service providers, intermediaries, data centres, body corporate and Government organisations". Vardhaka Pay is a body corporate. The June 2022 extension for MSMEs (effective 25 September 2022) has passed, so the Directions are fully in force.

| Ref | Requirement (plain English) | Applies? | Status | How Vardhaka Pay meets it | Document | Verification |
|-----|----------------------------|----------|--------|---------------------------|----------|--------------|
| CERTIN-(i) | Synchronise all ICT system clocks with the NTP servers of NIC or NPL, or servers traceable to them; entities spanning several geographies may use another accurate standard source that does not deviate from NIC/NPL | Yes | ⚠️ Partially implemented — ACT-007 | Laptops and office devices use NIC/NPL servers; AWS uses Amazon Time Sync with a drift check against NIC/NPL | [operations_security_policy.md](../policies/operations_security_policy.md) | Official text; FAQ Q41 on multi-geography time sources |
| CERTIN-(ii) | Report the cyber incidents listed in Annexure I to CERT-In **within 6 hours** of noticing them or being told about them (email incident@cert-in.org.in, phone 1800-11-4949, fax 1800-11-6969) | Yes | ⚠️ Partially implemented — ACT-006 | 24×7 on-call, 1-hour acknowledgement, CERT-In step in the response plan; met in INC-2026-001 and INC-2026-002 | [incident_management_policy.md](../policies/incident_management_policy.md), [incident_response_plan.md](../incidents/incident_response_plan.md), [incidents_log.md](../incidents/incidents_log.md) | Official text |
| CERTIN-(iii) | When ordered by CERT-In, provide information or assistance within the time and format specified; **designate a Point of Contact** and send its details to CERT-In (info@cert-in.org.in) in the Annexure II format | Yes | ✅ Implemented | The CISO is the Point of Contact; details sent to CERT-In on 2026-04-20 (sample data) and updated when the role holder changes | [incident_management_policy.md](../policies/incident_management_policy.md), [emergency_contacts_register.md](../run/registers/emergency_contacts_register.md) | Official text |
| CERTIN-(iv) | Enable logs of all ICT systems and keep them securely for a **rolling 180 days within Indian jurisdiction**; provide them with incident reports or on order | Yes | ⚠️ Partially implemented — ACT-007 | Logs kept 1 year in AWS Mumbai with write-once storage; a few log groups still on default retention | [operations_security_policy.md](../policies/operations_security_policy.md), [cloud_security_policy.md](../policies/cloud_security_policy.md) | Official text; FAQ Q35 notes logs may also be stored outside India if they can be produced in reasonable time |
| CERTIN-(v) | Data centres, VPS, cloud service and VPN service providers must register and keep validated subscriber details for 5 years | No | — | Vardhaka Pay does not provide hosting, VPS, cloud infrastructure or VPN services; it offers a business application | — | Official text; FAQ explains which VPN services are meant |
| CERTIN-(vi) | Virtual asset service providers, exchanges and custodian wallets must keep KYC and transaction records for 5 years | No | — | Vardhaka Pay does not deal in virtual assets | — | Official text |
| CERTIN-Annex-I | Types of reportable incidents include unauthorised access to IT systems/data, identity theft and phishing, data breach, data leak, malicious code, attacks on applications, attacks affecting **digital payment systems**, attacks on **cloud** systems and on **AI/ML** systems (20 types in total) | Yes | ✅ Implemented | The incident response plan requires an Annexure I check for every incident | [incident_response_plan.md](../incidents/incident_response_plan.md) | Official text |

---

## 3. Digital Personal Data Protection Act, 2023 (Act No. 22 of 2023)

The DPDP Rules, 2025 bring most of the Act's obligations into force on **13 May 2027** (see Section 4). Vardhaka Pay implements them now so that it is ready.

| Ref | Requirement (plain English) | Applies? | Status | How Vardhaka Pay meets it | Document | Verification |
|-----|----------------------------|----------|--------|---------------------------|----------|--------------|
| DPDP-s.5 | Every request for consent must be accompanied or preceded by a notice: the personal data and purpose, how to exercise rights, and how to complain to the Board | Yes | ✅ Implemented | Privacy notice in the app and website; employee privacy notice | [data_protection_policy.md](../policies/data_protection_policy.md) | Official text |
| DPDP-s.6 | Consent must be free, specific, informed, unconditional and unambiguous with a clear affirmative action, limited to the data needed for the purpose; it can be withdrawn at any time as easily as it was given | Yes | ✅ Implemented | Separate marketing consent; withdrawal in app settings | [data_protection_policy.md](../policies/data_protection_policy.md) | Official text (s.6(1), s.6(4)) |
| DPDP-s.7 | Certain legitimate uses do not need consent (for example, employment purposes) | Yes | ✅ Implemented | Employee data processed for employment purposes | [data_protection_policy.md](../policies/data_protection_policy.md) | Official text (employment purposes) |
| DPDP-s.8(1)–(2) | The Data Fiduciary is responsible for processing done on its behalf by a Data Processor, which may only be engaged under a valid contract | Yes | ✅ Implemented | Data processing terms with AWS, SMS provider, GSP and others | [supplier_security_policy.md](../policies/supplier_security_policy.md) | Official text |
| DPDP-s.8(3) | Ensure completeness, accuracy and consistency of personal data used for a decision about a person or shared with another Data Fiduciary | Yes | ✅ Implemented | AI outputs confirmed by users; forecasts not used for decisions about people | [aims_policy.md](../iso42001/policies/aims_policy.md) | Official text |
| DPDP-s.8(4) | Implement appropriate technical and organisational measures | Yes | ✅ Implemented | The ISMS itself | [isms_policy.md](../policies/isms_policy.md) | Official text |
| DPDP-s.8(5) | Protect personal data, including at Data Processors, by **reasonable security safeguards** to prevent a personal data breach | Yes | ⚠️ Partially implemented — ACT-021 | Encryption, access control, logging, backups; DLP being added | [data_protection_policy.md](../policies/data_protection_policy.md), [statement_of_applicability.md](../statement_of_applicability.md) | Official text |
| DPDP-s.8(6) | Give the **Board and each affected Data Principal** intimation of a personal data breach, in the prescribed form and manner | Yes (from 13 May 2027) | ⚠️ Partially implemented — ACT-029 | Process, roles and templates ready; Board channel still to be confirmed | [incident_management_policy.md](../policies/incident_management_policy.md), [incident_report_template.md](../incidents/incident_report_template.md) | Official text |
| DPDP-s.8(7)–(8) | Erase personal data when consent is withdrawn or the purpose is no longer served (unless the law requires retention), and make Data Processors erase it | Yes | ⚠️ Partially implemented — ACT-019 | Retention schedule; automated erasure for closed accounts in progress | [data_retention_disposal_policy.md](../policies/data_retention_disposal_policy.md) | Official text |
| DPDP-s.8(9) | Publish the business contact information of a DPO (if applicable) or a person who can answer Data Principals' questions | Yes | ✅ Implemented | DPO contact published in app and website | [data_protection_policy.md](../policies/data_protection_policy.md) | Official text |
| DPDP-s.8(10) | Establish an effective grievance redressal mechanism | Yes | ✅ Implemented | Requests logged in Jira; 30-day internal target | [data_protection_policy.md](../policies/data_protection_policy.md) | Official text |
| DPDP-s.9 | Verifiable parental consent for children's data; no tracking or targeted advertising directed at children | Limited | ✅ Implemented | Business service not directed at children; any child data found is deleted | [data_protection_policy.md](../policies/data_protection_policy.md) | Official text (s.9(1), s.9(3)) |
| DPDP-s.10 | Extra duties (DPO based in India, independent data auditor, periodic impact assessments) for **Significant Data Fiduciaries** notified by the Government | No | — | Vardhaka Pay has not been notified as a Significant Data Fiduciary; it names a DPO voluntarily | [roles_and_responsibilities_policy.md](../policies/roles_and_responsibilities_policy.md) | Official text |
| DPDP-s.11 | Right to obtain a summary of personal data, processing activities, and the Data Fiduciaries and Processors it was shared with | Yes | ✅ Implemented | Access requests handled by the DPO | [data_protection_policy.md](../policies/data_protection_policy.md) | Official text |
| DPDP-s.12 | Right to correction, completion, updating and erasure | Yes | ✅ Implemented | In-app editing; erasure requests through the DPO | [data_protection_policy.md](../policies/data_protection_policy.md) | Official text |
| DPDP-s.13 | Right to readily available grievance redressal, before complaining to the Board | Yes | ✅ Implemented | As s.8(10) | [data_protection_policy.md](../policies/data_protection_policy.md) | Official text |
| DPDP-s.14 | Right to nominate another person to exercise rights on death or incapacity | Yes | ✅ Implemented | Nomination form available through the DPO | [data_protection_policy.md](../policies/data_protection_policy.md) | Official text (s.14(1)) |
| DPDP-s.16 | The Government may restrict transfers to notified countries or territories | Yes | ✅ Implemented | Customer data stays in India; DPO approves any new transfer abroad (GitHub source code approved) | [data_protection_policy.md](../policies/data_protection_policy.md), [cloud_security_policy.md](../policies/cloud_security_policy.md) | Official text |
| DPDP-Schedule | Penalties up to ₹250 crore (no reasonable security safeguards), ₹200 crore (failure to notify a breach; children's data obligations), ₹150 crore (Significant Data Fiduciary duties), ₹50 crore (other breaches); up to ₹10,000 for Data Principals breaching their duties | Yes | — | Drives the very low risk appetite for personal data | [risk_assessment_policy.md](../policies/risk_assessment_policy.md) | Official text (amounts); mapping of amounts to items not verified |

---

## 4. Digital Personal Data Protection Rules, 2025

| Ref | Requirement (plain English) | Applies? | Status | How Vardhaka Pay meets it | Document | Verification |
|-----|----------------------------|----------|--------|---------------------------|----------|--------------|
| DPDPR-Commencement | Notified 13 November 2025. Rules 1, 2 and 17–21 apply immediately; Rule 4 (Consent Managers) after 1 year (13 November 2026); Rules 3, 5–16, 22 and 23 after 18 months (**13 May 2027**) | Yes | — | Readiness programme tracked by the DPO | [data_protection_policy.md](../policies/data_protection_policy.md) | Secondary |
| DPDPR-Notice | The notice must be understandable on its own and give an itemised description of personal data, the specified purposes, the goods or services, and a link to withdraw consent and exercise rights | Yes (from 13 May 2027) | ⚠️ Partially implemented — ACT-029 | Notice exists; to be checked against the final Rule wording | [data_protection_policy.md](../policies/data_protection_policy.md) | Secondary |
| DPDPR-Safeguards | Reasonable security safeguards "such as" encryption, obfuscation, masking or virtual tokens; access control; monitoring and logging; continuity measures (e.g., backups); contract terms with Data Processors; log retention for detection of breaches | Yes (from 13 May 2027) | ⚠️ Partially implemented — ACT-021 | Mapped to ISO 27001 controls A.8.24, A.5.15, A.8.15, A.8.13, A.5.20 | [data_protection_policy.md](../policies/data_protection_policy.md) | Secondary |
| DPDPR-Breach | Personal data breach: intimate each affected Data Principal **without delay** through their account or registered contact; intimate the Board **without delay**, and give a **detailed report within 72 hours** of becoming aware (or longer if the Board allows on written request) | Yes (from 13 May 2027) | ⚠️ Partially implemented — ACT-029 | Process in place; Board channel to be confirmed | [incident_management_policy.md](../policies/incident_management_policy.md) | Secondary |
| DPDPR-8(3) | Retain personal data, related traffic data and processing logs for **at least 1 year** for the purposes in the Seventh Schedule, even after the purpose is fulfilled | Yes (from 13 May 2027) | ✅ Implemented | Logs and AI processing metadata kept 1 year | [data_retention_disposal_policy.md](../policies/data_retention_disposal_policy.md) | Secondary |
| DPDPR-Grievance | Resolve grievances within a reasonable time **not exceeding 90 days**; publish how Data Principals can exercise their rights | Yes (from 13 May 2027) | ✅ Implemented | 30-day internal target | [data_protection_policy.md](../policies/data_protection_policy.md) | Secondary |

---

## 5. Law in force until 13 May 2027

| Ref | Requirement (plain English) | Applies? | Status | How Vardhaka Pay meets it | Document | Verification |
|-----|----------------------------|----------|--------|---------------------------|----------|--------------|
| ITA-s.43A / SPDI Rules 2011 | A body corporate handling "sensitive personal data or information" (which includes financial information such as bank account details) must implement reasonable security practices; these remain in force until the DPDP Act's main provisions start | Yes (until 13 May 2027) | ✅ Implemented | The ISMS; payout bank accounts classified TLP:RED | [data_classification_policy.md](../policies/data_classification_policy.md) | Secondary (that the SPDI Rules remain in force during the transition); categories of SPDI not verified |
| ITA-s.72A | Disclosure of personal information in breach of a lawful contract is an offence; continues to apply | Yes | ✅ Implemented | Confidentiality agreements and access control | [confidentiality_agreement_template.md](../procedures/confidentiality_agreement_template.md) | Secondary |

---

## 6. Requirements passed down by contract (RBI-regulated partners)

| Ref | Requirement (plain English) | Applies? | Status | How Vardhaka Pay meets it | Document | Verification |
|-----|----------------------------|----------|--------|---------------------------|----------|--------------|
| RBI-ITO-2023 | The RBI Master Direction on Outsourcing of IT Services (10 April 2023, in force from 1 October 2023) applies to regulated entities such as banks; they pass requirements (security controls, audit rights, incident notification, business continuity) to technology service providers by contract | Via contract | ✅ Implemented | Partner bank's annual assessment; supplier-style obligations accepted | [compliance_policy.md](../policies/compliance_policy.md), [audit_log.md](../run/logs/audit_log.md) | Secondary (law-firm summaries and the RBI listing page) |
| RBI-Data-Local | Payment system data must be stored only in India (requirement on payment system operators, passed down by the payment aggregator's contract) | Via contract | ✅ Implemented | All payment data in AWS Mumbai and Hyderabad; other regions blocked | [cloud_security_policy.md](../policies/cloud_security_policy.md) | Not verified (RBI circular not retrieved in this project) |

---

## 7. Open items

| Item | Action |
|------|--------|
| Confirm the Data Protection Board's breach-intimation channel and check the privacy notice against the final DPDP Rules wording before 13 May 2027 | ACT-029 |
| Have Indian counsel review this overlay, especially rows marked "Not verified" | ACT-029 |

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | 2026-11-27 | DPO | ISMS Owner | Created for Vardhaka Pay: CERT-In Directions verified against the official text and FAQ; DPDP Act verified against the gazette text; DPDP Rules 2025 against secondary sources; transitional law and RBI requirements passed down by contract; verification level stated for every row |
