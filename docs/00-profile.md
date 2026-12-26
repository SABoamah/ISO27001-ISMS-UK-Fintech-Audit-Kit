# AsterPay UK Ltd

**AsterPay UK Ltd · Simulation · v1.0**  
Owner: COO. Reference: Scenario. Portfolio snapshot: 26 December 2026.

A London payments company with 118 staff helps UK SMEs pay suppliers and run payroll. For this exercise it is an FCA-authorised payment institution providing credit transfers through one sponsor bank. It neither accepts deposits nor issues electronic money. There is no real authorisation, customer information or certification.

## How a payment moves

1. A payroll administrator uploads a batch to the portal. The API checks tenant membership, file totals and duplicate references.
2. A different authorised operator releases it. AsterPay records the instruction and screening response under a unique payment ID.
3. The sponsor bank sends the transfer via Faster Payments. A timeout leaves the item pending until the bank confirms its state.
4. Finance matches bank acknowledgements, the internal ledger and the relevant funds account. Support sees masked case information.

## The decision facing management

A proposed January capacity increase would double payroll volume. The November audit found that administrators were missing from reviews and a recovery exercise ran late. Management must decide whether the evidence supports expansion. Start with [the report](15-report.md).
