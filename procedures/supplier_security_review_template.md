# Supplier Security Review Template

## 📋 **Supplier Information**
| **Field**               | **Details**                          |
|-------------------------|--------------------------------------|
| Supplier Name             |                                      |
| Contact Person          |                                      |
| Contact Email           |                                      |
| Contact Phone           |                                      |
| Services Provided       |                                      |
| Contract Start Date     |                                      |
| Contract End Date       |                                      |
| Supplier tier (Critical / Standard / Low) |                    |
| Vardhaka Pay data shared (classification) |                    |

---

## 🔐 **Security Assessment**

### 1. **Information Security Policies**
- Does the supplier have documented information security policies? ☐ Yes ☐ No
- If yes, provide details:
  ________________________________________________________

### 2. **Compliance with Standards**
- Does the supplier comply with ISO 27001:2022 or equivalent standards? ☐ Yes ☐ No
- If yes, provide certification details:
  ________________________________________________________

### 3. **Data Protection**
- Where is Vardhaka Pay data stored and processed (country and region)? ________________ (TLP:AMBER and TLP:RED data must stay in India unless the DPO approves)
- Will the supplier act as a Data Processor under the DPDP Act, with a written contract? ☐ Yes ☐ No ☐ Not applicable
- Does the supplier encrypt data in transit and at rest? ☐ Yes ☐ No
- Describe the encryption methods used:
  ________________________________________________________

### 4. **Access Management**
- Does the supplier implement least-privilege access controls? ☐ Yes ☐ No
- Does the supplier use multi-factor authentication (MFA) for remote access? ☐ Yes ☐ No

### 5. **Incident Response**
- Does the supplier have an incident response plan? ☐ Yes ☐ No
- Does the supplier commit to reporting security incidents within 24 hours (within 6 hours for Critical suppliers, so Vardhaka Pay can meet the CERT-In deadline)? ☐ Yes ☐ No
- Can the supplier provide logs needed for a CERT-In request? ☐ Yes ☐ No

### 6. **Audit and Compliance**
- Does the supplier allow the organization to audit their security practices? ☐ Yes ☐ No
- Has the supplier provided evidence of compliance with this template? ☐ Yes ☐ No

### 7. **AI Usage**
- Does the supplier use AI systems to process organizational data? ☐ Yes ☐ No
- If yes, describe the AI systems used, their purpose, any AI sub-processors, and data retention practices:
  ________________________________________________________
- If yes: is Vardhaka Pay data used to train or improve models? ☐ Yes ☐ No
- If yes: has the supplier provided AI system documentation (e.g., model card, intended use, limitations)? ☐ Yes ☐ No
- If yes: does the contract give Vardhaka Pay AI-specific audit rights and notice of significant model changes, as required by the [Supplier Security Policy](../policies/supplier_security_policy.md)? ☐ Yes ☐ No

---

## 📝 **Assessment Summary**
| **Category**            | **Compliance Status** (☐ Compliant ☐ Non-Compliant ☐ Partial) | **Notes**                          |
|-------------------------|---------------------------------------------------------------|------------------------------------|
| Information Security Policies | ☐ Compliant ☐ Non-Compliant ☐ Partial                          |                                    |
| Compliance with Standards     | ☐ Compliant ☐ Non-Compliant ☐ Partial                          |                                    |
| Data Protection                | ☐ Compliant ☐ Non-Compliant ☐ Partial                          |                                    |
| Access Management              | ☐ Compliant ☐ Non-Compliant ☐ Partial                          |                                    |
| Incident Response              | ☐ Compliant ☐ Non-Compliant ☐ Partial                          |                                    |
| Audit and Compliance           | ☐ Compliant ☐ Non-Compliant ☐ Partial                          |                                    |
| AI Usage                       | ☐ Compliant ☐ Non-Compliant ☐ Partial                          |                                    |

---

## ✅ **Approval**
| **Role**               | **Name**               | **Signature** | **Date**              |
|------------------------|------------------------|---------------|-----------------------|
| Supplier Representative  |                        |               |                       |
| Reviewer           |                        |               |                       |

---

## 📌 **Notes**
- This template shall be completed for all new suppliers before engagement.
- Existing suppliers shall be reassessed annually using this template.
- Completed reviews are saved as records in `run/records/` and the supplier's dates are updated in the [Suppliers Register](../run/registers/suppliers_register.md).

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | COO | ISMS Owner | Initial version |
| 1.1 | 2026-11-27 | COO | ISMS Owner | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): supplier tier and data shared, data location and DPDP Data Processor questions, 6-hour notice for critical suppliers and CERT-In log support, AI training, documentation and audit-rights questions, link to records and the register |
