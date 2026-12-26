# Scope and interfaces

**AsterPay UK Ltd · Simulation · v1.0**  
Owner: COO. Reference: 4.3, 4.4. Portfolio snapshot: 26 December 2026.

The ISMS covers design, delivery and support of UK SME payments from receipt of an instruction through screening, release, settlement reconciliation, incident handling and customer support. It includes staff, contractors, the London office, remote work, code, CI, corporate identities, managed devices, UK South production and UK West recovery.

## Boundaries

|Interface|Outside AsterPay control|Responsibility retained|
|---|---|---|
|Sponsor bank|Bank ledger and payment rail operation|Authenticate messages, confirm settlement, reconcile and escalate timeouts|
|Cloud operator|Physical facility and underlying utilities|Review assurance scope, configure access and test restoration|
|Screening service|Supplier platform administration|Limit fields, approve locations and monitor changes|
|Landlord|Building plant and perimeter cameras|Inspect access assurance and manage visitors inside the office|

Outsourced dependencies remain in risk assessment. No ISO management system clause is excluded. The only Annex A exclusion is explained in the [SoA](07-soa.csv).

The COO approves boundary changes after Privacy and Risk review data flows, suppliers, testing resources and rollback. Update the inventory, risk register, treatment plan and SoA before release. Monthly monitoring feeds audit, management review and the next cycle.
