# Applicability decisions

**AsterPay UK Ltd · Simulation · v1.0**  
Owner: Security lead. Reference: 6.1.3. Portfolio snapshot: 26 December 2026.

All 93 Annex A references have been considered. 92 apply. Six are partially implemented, 86 are recorded as implemented by their owners and A.8.30 is excluded because all development is internal. The counts are management assertions at 26 December, not 93 independent test results.

The [SoA](07-soa.csv) uses short original working labels. Each row names a primary risk and the artefact to inspect. An evidence request is not proof of operation. The [checklist](14-checklist.csv) identifies actual simulated testing. Shared physical controls remain applicable through provider assurance.

AsterPay also requires a unique batch key, duplicate suppression and two-person release for payments. Payments owns these additional measures under R01 and R04. Test a replay and attempt a same-user release in a synthetic environment.
