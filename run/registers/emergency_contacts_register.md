# Emergency Contacts Register

> **Illustrative sample data — fictional organisation.** Internal, supplier and client contacts are fictional
> (`.example` addresses and placeholder numbers). **Authority contacts are real public contacts**, checked on the
> date shown; re-check them at every review.

This register is the single source of truth for emergency contacts used during incidents, business continuity and disaster recovery events. It is referenced by the [Business Continuity Plan](../../procedures/business_continuity_plan.md), the [Disaster Recovery Plan](../../procedures/disaster_recovery_plan.md) and the [Incident Response Plan](../../incidents/incident_response_plan.md).

## Internal Contacts

| **Role**                 | **Name** | **Email** | **Phone**       | **Notes** |
|--------------------------|----------|-----------|-----------------|-----------|
| CEO                      | Kavya Raman | kavya.raman@vardhakapay.example | +91 80 0000 0101 | Accepts High risks; approves external statements |
| COO / ISMS Owner         | Meera Kulkarni | meera.kulkarni@vardhakapay.example | +91 80 0000 0102 | Business continuity lead |
| CISO                     | Vikram Nair | vikram.nair@vardhakapay.example | +91 80 0000 0103 | Incident commander; CERT-In point of contact |
| Security on-call (24×7)  | Rota | security-oncall@vardhakapay.example | +91 80 0000 0199 | Paged automatically for high-severity alerts |
| CTO                      | Rohan Iyer | rohan.iyer@vardhakapay.example | +91 80 0000 0104 | Disaster recovery lead |
| DPO (Head of Legal & Compliance) | Farah Siddiqui | dpo@vardhakapay.example | +91 80 0000 0105 | Data Protection Board and Data Principal notifications |
| IT Administrator         | Divya Menon | it@vardhakapay.example | +91 80 0000 0106 | Account lockouts, laptop wipe |
| Head of Customer Success | Ritu Kapoor | support-lead@vardhakapay.example | +91 80 0000 0107 | Customer communication |

## Suppliers

| **Supplier**    | **Contact** | **Email**                | **Phone**       | **Notes** |
|-----------------|-------------|--------------------------|-----------------|-----------|
| AWS Support (Business plan) | Support case | Through the AWS Support Center console | — | Severity "Production system down" for outages |
| Sahyog Payments *(fictional)* | Merchant risk desk | risk@sahyogpayments.example | +91 22 0000 0201 | Must be told of incidents affecting payments, as required by contract |
| Deccan Commercial Bank *(fictional)* | Partnership manager | partnerships@deccanbank.example | +91 40 0000 0301 | Must be told of incidents affecting settlement |
| TeleBridge SMS *(fictional)* | Support | support@telebridge.example | +91 80 0000 0401 | OTP delivery failures |

## Clients

| **Client** | **Contact** | **Email** | **Phone** | **Notes** |
|------------|-------------|-----------|-----------|-----------|
| All merchants | Status page and in-app banner | status.vardhakapay.example | — | Customer Success sends emails for incidents affecting a merchant's data |

## Authorities

Checked on 2026-11-27.

| **Authority**                        | **Contact** | **Email** | **Phone** | **Notes** |
|--------------------------------------|-------------|-----------|-----------|-----------|
| CERT-In (Indian Computer Emergency Response Team) — Incident Response Help Desk | Ministry of Electronics and Information Technology, Electronics Niketan, 6, CGO Complex, Lodhi Road, New Delhi 110003 | incident@cert-in.org.in | +91-11-22902657; toll-free +91-1800-11-4949; toll-free fax +91-1800-11-6969 | Report reportable incidents within 6 hours. Source: [CERT-In contact page](https://www.cert-in.org.in/s2cMainServlet?pageid=CONTACTUS) |
| National Cyber Crime Reporting Portal (Ministry of Home Affairs) | Online complaint | [cybercrime.gov.in](https://cybercrime.gov.in) | 1930 (national cyber fraud helpline) | For payment fraud and cybercrime affecting the Company or merchants; call 1930 quickly for financial fraud |
| Data Protection Board of India | Digital channel as notified by the Board | — | — | Personal data breach intimation under the DPDP Act. **Channel to be confirmed** by the DPO from official MeitY or Board notices before it is needed (ACT-029, [India overlay](../../india/statement_of_applicability_india.md)) |
| Bengaluru City Police — local police station / cybercrime police | Nearest police station | — | 112 (emergency) | For theft of equipment and physical security incidents |

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | COO | ISMS Owner | Initial version |
| 1.1 | 2026-11-27 | COO | ISMS Owner | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): fictional internal, supplier and client contacts; real Indian authority contacts (CERT-In from its official contact page, National Cyber Crime Reporting Portal, Data Protection Board marked to be confirmed) |
| 1.2 | 2026-11-27 | COO | ISMS Owner | Data Protection Board entry linked to ACT-029 |
