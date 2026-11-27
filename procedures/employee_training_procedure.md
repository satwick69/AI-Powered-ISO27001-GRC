# Employee Security Awareness Training Procedure

## 1. Purpose
This procedure ensures all Vardhaka Pay employees receive regular training on information security policies and best practices in alignment with the **[Human Resource Security Policy](../policies/human_resource_security_policy.md)** and **ISO 27001:2022 Control A.6.3 — Information security awareness, education and training**.

## 2. Scope
This procedure applies to all employees (full-time, part-time, interns), contractors, and third-party suppliers with access to Company systems or data.

## 3. Training Program

The **session type** names below are used in the [Training Log](../run/logs/training_log.md). Required frequencies:

| Session type | Audience | Required frequency |
|--------------|----------|--------------------|
| Onboarding | All new joiners | Within 30 days of joining |
| Annual refresher | All staff | Every 12 months |
| Phishing simulation | All staff | Every quarter (3 months) |
| Secure coding | Engineers and Data & AI team | Every 12 months |
| Customer Success fraud awareness | Customer Success team | Every 6 months |
| Incident response exercise | Security, SRE and leadership | Every 12 months |

### 3.1 Onboarding / Initial Training
- **Audience**: All new hires and contractors.
- **When**: Within 30 days of joining (before access to production or payout data).
- **Format**: Online module + 30-minute live session with the CISO. Duration: 60 minutes in total.
- **Topics**:
  - Information Security Policy and Acceptable Use Policy
  - Personal data and the DPDP Act: what employees must and must not do
  - Incident reporting: Slack `#security`, the 6-hour CERT-In deadline and why speed matters
  - Access control: SSO, MFA and security keys
  - Payment fraud: never ask a merchant for an OTP, PIN or password
  - Safe browsing, email and AI tool use

### 3.2 Annual Refresher Training
- **Audience**: All employees and contractors.
- **When**: Every 12 months, in April at the start of the financial year.
- **Format**: Online module + quiz. Duration: 45 minutes.
- **Topics**:
  - Updates to policies and procedures
  - Emerging threats (phishing, UPI and payment fraud, ransomware, social engineering, deepfake voice calls)
  - Safe use of AI systems (employees who use AI systems only)
  - Remote work security

### 3.3 Role-Specific Training
- **Engineers and Data & AI**: Secure coding — OWASP Top 10, API Security Top 10 and Top 10 for LLM Applications; secrets handling; threat modelling.
- **Customer Success**: Fraud awareness — verifying callers, payout account change rules, recognising social engineering. Every 6 months.
- **Security, SRE and leadership**: Incident response exercise (tabletop), including a CERT-In reporting drill.
- **Managers**: Risk management, access approvals and compliance; workshops as needed.

### 3.4 Quarterly Phishing Simulations
- **Audience**: All employees.
- **Format**: Simulated phishing emails and messages, including fake payment-related emails.
- **Frequency**: Quarterly.
- **Follow-up**: Employees who click receive immediate feedback and a short targeted module. The click rate is ISMS objective O4 (below 5%).

## 4. Training Delivery

### 4.1 Online Modules
- **Platform**: Learning Management System (LMS) connected to Google Workspace SSO.
- **Assessment**: Participants shall achieve a score of **80% or higher** on quizzes.

### 4.2 Topics Reference Table
| **Topic** | **Description** |
|---|---|
| Introduction to Information Security | Overview of information security, its importance, and organizational policies. |
| Phishing and Social Engineering | How to recognize and respond to phishing attacks. |
| Payment Fraud | How fraudsters target merchants and payout accounts; what staff must never ask for. |
| Password Security | Best practices for creating and managing strong passwords with Bitwarden. |
| Multi-Factor Authentication (MFA) | Importance of MFA and how to use security keys. |
| Safe Browsing and Email Practices | How to browse safely and handle emails securely. |
| Incident Reporting | How to report security incidents and suspicious activities, and the 6-hour CERT-In deadline. |
| Data Protection and Privacy | The DPDP Act, Data Principal rights and the Company's data protection rules. |
| Remote Work Security | Best practices for securing remote work environments. |
| Safe Use of AI Systems | Avoiding sensitive data in prompts, critically evaluating AI-generated outputs, and recognizing AI-specific threats such as prompt injection. |

## 5. Training Records
- Record each session in the [Training Log](../run/logs/training_log.md), with the session type, date, audience and completion rate; individual completions are kept in the LMS.
- Track completion rates, quiz scores, and phishing simulation results.
- Follow up with employees who miss training deadlines; access may be suspended after 14 days overdue.

## 6. Evaluation and Improvement
- Collect participant feedback after each training session.
- Review the training program every 12 months and update content to reflect new threats and policy changes.

## 7. Compliance
Non-compliance with this procedure may result in disciplinary action, up to and including termination of employment or contracts.

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | Chief People Officer (CPO) | ISMS Owner | Initial version |
| 1.1 | 2026-11-27 | Chief People Officer (CPO) | ISMS Owner | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): table of session types and required frequencies used by the training log, DPDP and payment fraud topics, CERT-In 6-hour awareness, Customer Success fraud training every 6 months, incident response exercise, LLM security for engineers, phishing click-rate objective, records in the training log |
