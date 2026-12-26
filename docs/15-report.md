# IA26 internal audit report

**AsterPay UK Ltd · Simulation · v1.0**  
Owner: Independent audit lead. Reference: 9.2.2. Portfolio snapshot: 26 December 2026.

Issued 24 November 2026 to the audit committee. The ISMS is operating but assurance over privileged access is insufficient. Defer the proposed volume increase and certification readiness decision. One major and three minor nonconformities require action. One improvement is advisory.

## Basis and limitation

The [plan](13-programme.md) covers August to October. The [workpapers](14-checklist.csv) contain 12 tests across clauses 4 to 10 and selected controls. Provider facilities were not inspected. No claim is made about untested controls or legal compliance.

### NC01 · Major · A.8.2 · R02

09-access requires complete monthly review. Two October privileged accounts were absent and lacked approvals. Static spreadsheet excluded new role types. No completeness check detected the omission. Suspend both accounts and review activity. Evidence E02. Owner: Identity lead. Due 2027-02-28.

### NC02 · Minor · A.5.30 · R06

The October restore exceeded its 120-minute target by 36 minutes. Recovery image preparation started only after invocation. Pre-stage the recovery image and confirm queue totals. Evidence E03. Owner: Platform. Due 2027-01-31.

### NC03 · Minor · A.5.22 · R07

One of three supplier changes lacked the assessment required by policy 12. Shared mailbox had no deputy during absence. Pause additional transfers and assess CH03. Evidence E04. Owner: Procurement. Due 2027-01-15.

### NC04 · Minor · A.6.3 · R08

Two staff missed the induction training deadline in policy 10. Late starter feed ran only monthly. Complete both courses on 27 November. Evidence E05. Owner: Privacy lead. Due 2026-12-20.

### OFI01 · OFI · A.8.32 · R09

All four sampled approvals existed. One record needed manual lookup. Different release templates use different field names. Keep existing approval history. Evidence E06. Owner: Engineering. Due 2027-01-31.

## Why the grades differ

The October omission repeats a July warning across the same process. The review could never identify every identity from its static list. That design weakness makes NC01 systemic even though the intervening months reconciled. Missing approval evidence does not establish misuse.

NC02 concerned one failed technology target. The checkpoint was nine minutes old and the service cleared in 200 minutes, within the four-hour tolerance. The business service still needs a peak-load test. NC03 and NC04 were bounded exceptions. The [action log](16-actions.csv) includes subsequent follow-up.
