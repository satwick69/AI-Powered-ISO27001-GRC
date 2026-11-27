# Physical and Environmental Security Policy

## 1. Purpose
This policy ensures the protection of Vardhaka Pay's physical assets and facilities from unauthorized access, damage, or interference in alignment with **ISO 27001:2022 (Controls A.7.1 – A.7.14)**, which cover physical security perimeters, entry controls, equipment protection, environmental threats, and secure disposal of equipment.

## 2. Scope
This policy applies to all employees, contractors, and third parties with access to the Company's physical facilities or assets.

**Facilities in scope:** the Bengaluru head office — one leased floor in a commercial building. The Company has **no server room or data centre**: all production systems run in AWS, whose physical security is AWS's responsibility (see the [Cloud Security Policy](cloud_security_policy.md)). The office holds only laptops, the network rack and printers.

## 3. Policy Statements
### 3.1 Secure Areas and Entry
- The building's reception and turnstiles form the outer perimeter; the Vardhaka Pay floor is entered only with a personal access badge.
- The network rack is in a locked cabinet; keys are held by the IT Administrator and the COO.
- Visitors sign in at reception, wear a visitor badge, and are escorted at all times. Visitor records are kept for 90 days.
- CCTV covers the floor's entry points; footage is kept for 30 days and viewed only for security investigations.
- Badges of leavers are deactivated on their last day (see the [Onboarding and Offboarding Procedure](../procedures/onboarding_offboarding_procedure.md)).

### 3.2 Equipment Security
- Laptops shall be protected from physical damage, theft, or unauthorized access; lockers are provided for overnight storage.
- Equipment used off-premises follows the [Mobile Device and Teleworking Policy](mobile_device_policy.md).
- Network equipment is maintained under supplier warranty; maintenance visits are escorted.
- Equipment shall be disposed of securely as defined in the [Disposal and Destruction Policy](disposal_destruction_policy.md).

### 3.3 Environmental Controls
- Fire detection and suppression are provided by the building and inspected by the building management; staff take part in the building's fire drills.
- The network rack has a UPS (at least 30 minutes) and the building has generator backup.
- **Climate and weather**: Monsoon flooding and power cuts in Bengaluru can make the office unusable. Because all systems are in the cloud and all staff can work from home on managed laptops, an office closure does not stop the service (see VP-RISK-018 in the [Risk Register](../risks/risks_register.md) and the [Business Continuity Plan](../procedures/business_continuity_plan.md)).
- Cabling for the network rack is inside the leased floor and not accessible to the public.

## 4. Compliance
Non-compliance with this policy may result in disciplinary action, up to and including termination of employment or contracts.

---

## Changelog

| Version | Date | Owner | Approver | Changes |
|---------|------|-------|----------|---------|
| 1.0 | TBD | COO | ISMS Owner | Initial version |
| 1.1 | 2026-11-27 | COO | ISMS Owner | Adapted for Vardhaka Pay from the llm-iso27001 template (6507e6b): single leased office with no server room (AWS shared responsibility), badge entry, locked network rack, visitor and CCTV retention, building fire safety, UPS and generator, monsoon flooding and power cuts handled through remote working |
