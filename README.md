# AsterPay UK · ISO 27001 ISMS and internal audit kit

**Samuel Addo-Boamah**  ·  UK fintech portfolio  ·  26 December 2026

A fictional UK payment institution wants to double payroll capacity. Should management approve the change when two privileged identities are missing from its review?

**Recommendation: defer expansion.** The access review missed 2 of 12 accounts. The recovery test also missed its technical target by 36 minutes. Neither observation proves customer loss. This repository shows what an auditor can conclude and what evidence would change that decision.

All records are simulated. This is an independent learning project, not an audit of a real firm, a claim of employment or an ISO certificate.

## Explore the case

Open the local **AsterPay.html** file in a browser after extracting the ZIP. On GitHub, open the documents below. CSV files can be filtered in a spreadsheet.

| Document|Accountable role|ISO reference |
|---|---|---|
| [Information assets](docs/04-assets.csv) | IT lead | A.5.9 |
| [Risk register](docs/05-risks.csv) | Risk lead | 6.1.2, 8.2 |
| [Treatment and acceptance](docs/06-treatment.csv) | Risk lead | 6.1.3, 8.3 |
| [Statement of Applicability](docs/07-soa.csv) | ISMS lead | 6.1.3 d |
| [AsterPay UK Ltd](docs/00-profile.md) | COO | Scenario |
| [Context and UK obligations](docs/01-context.md) | Compliance | 4.1, 4.2, 4.4 |
| [Scope and interfaces](docs/02-scope.md) | COO | 4.3, 4.4 |
| [Risk assessment and treatment](docs/03-method.md) | Risk lead | 6.1, 8.2, 8.3 |
| [Applicability decisions](docs/07-summary.md) | Security lead | 6.1.3 |
| [Information security policy](docs/08-security.md) | CEO | 5.1 to 5.3, 6.2 |
| [Access control policy](docs/09-access.md) | Identity lead | A.5.15 to A.5.18, A.8.2 to A.8.5 |
| [Acceptable use and AI policy](docs/10-use.md) | IT lead | A.5.10, A.6.7, A.7.7 |
| [Incident management policy](docs/11-incidents.md) | Incident lead | A.5.24 to A.5.28, A.6.8 |
| [Supplier security policy](docs/12-suppliers.md) | Procurement | A.5.19 to A.5.23 |
| [Internal audit programme and plan](docs/13-programme.md) | Audit chair | 9.2 |
| [Simulated evidence extracts](docs/evidence.csv) | Audit lead | 9.2 |
| [October admin review](docs/admin-review.csv) | Identity lead | A.8.2 |
| [Completed internal audit checklist](docs/14-checklist.csv) | Audit lead | 9.2 |
| [Findings and corrective actions](docs/16-actions.csv) | Audit lead | 10.2 |
| [IA26 internal audit report](docs/15-report.md) | Independent audit lead | 9.2.2 |
| [Management review minutes](docs/17-review.md) | CEO | 9.3 |
| [Source notes and limits](docs/18-sources.md) | Compliance | 4.2 |
| [Document register](docs/document-register.md) | ISMS lead | 7.5 |

## Reperform the access test

1. Open [the 12 identities](docs/admin-review.csv). Count all rows, then count signed decisions. ID11 and ID12 have neither a review nor an approval reference.
2. Compare AS02 and R02 in the inventory and register. Explain why MFA does not eliminate an inappropriate entitlement. The current score is 15.
3. Find A.8.2 and A.5.18 in the SoA. Compare E02 to WP06 and NC01. The July warning explains why this is more than a missing signature.
4. Inspect T02 and the action log. Do not lower risk when the export is automated. Obtain two complete reviews and re-evaluate the risk with the owner.

## Run the tools

From the extracted repository root with Python 3.11 or later, no dependencies required:

```sh
python tools/validate.py
python -m unittest discover -s tests -v
python tools/import_findings.py examples/sample-findings.csv
python tools/import_findings.py examples/sample-findings.csv --out staged.csv
python tools/new_company.py --name "Demo Payments" --prefix DP --out ../demo-isms
```

Use --append instead of --out to append a validated follow-up to the action log in a working copy. Update the narrative and register separately. The HTML is a frozen presentation of the original case. The blank starter contains CSV headings, the control catalogue and writing prompts. It intentionally contains no AsterPay findings.

## Limits and credit

The [UK source notes](docs/18-sources.md) identify the regulatory assumptions. Automated checks verify data relationships and arithmetic, not compliance or the truth of evidence.

Project structure inspired by [Daksh Shah’s reference repository](https://github.com/dakshshah9135/iso27001-isms-audit-kit). This UK case, scripts, working control labels and examples were written independently. No standard text or third-party code is bundled. No publication licence is granted for the portfolio by default.
