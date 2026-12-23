# Project 8 — Enterprise IAM Automation & Access Auditing

**Microsoft Entra ID | Microsoft Graph PowerShell | Identity Governance Fundamentals | Access Review Automation**

## Overview

This personal, non-production lab extends the Harbor View identity lifecycle and enterprise SSO projects. It compares expected access under a small, department-based policy against direct security-group membership and direct assignments to one enterprise application. The workflow collects read-only directory data, evaluates access, and produces reviewable results.

**Evidence provenance:** This publication package was reconstructed with assistance from the original December 23, 2026 terminal screenshots because the original local files could not be transferred. The PNG captures are genuine cropped/redacted lab evidence. The PowerShell scripts, offline tests, Markdown and example CSV reports are reconstructed implementations or transcriptions, not verified byte-for-byte copies. The original lab passed six tests; the reconstructed scripts have not been run in this packaging environment. Run them locally before representing the replacement implementation as tested.

## Observed lab results

| Metric | Observed |
|---|---:|
| User accounts evaluated | 9 |
| Enabled / disabled accounts | 8 / 1 |
| Security groups inventoried | 4 |
| Direct group memberships | 7 |
| Direct enterprise application user assignments | 2 |
| Initial false-positive findings | 2 |
| Corrected baseline discrepancies | 0 |
| Simulated violations detected | 2 of 2 |
| Original offline test cases passed | 6 of 6 |
| Original CSV reports generated | 7 |

## Access policy

| Department | Expected group |
|---|---|
| Engineering | SG-Engineering |
| Finance | SG-Finance |
| Human Resources | SG-HR |
| IT Support | SG-IT-Support |

Enabled fictional users Alex Carter and Daniel Miller are approved for direct Harbor View SSO assignments. Disabled users are expected to have neither group membership nor direct app assignments. In this lab policy, accounts without a mapped department are expected to have no memberships. Unknown departments require manual policy review before adapting to other tenants.

## Troubleshooting

Two HR members were initially marked REVIEW even though both group names looked identical. Character inspection exposed an extra trailing space (U+0020) in the HR group's actual display name. The original audit normalized whitespace and reran successfully, finding zero discrepancies under the defined lab policy. No directory change was needed to fix the comparison. In a production audit, immutable object IDs should replace display-name-based policy matching.

## Validation

Two local simulations tested detection of an unauthorized direct app assignment and a disabled user retaining group membership. The original offline suite also tested a valid baseline, whitespace normalization, missing required group membership and missing approved app assignment. Simulations did not change the live tenant.

## Repository contents

- [Architecture and data flow](architecture/iam-audit-architecture.md)
- [Implementation and reproduction guide](docs/implementation-guide.md)
- [Evidence and validation index](docs/evidence-index.md)
- [Audit function](scripts/Get-LabAccessAudit.ps1)
- [Read-only Graph runner](scripts/Invoke-IAMAudit.ps1)
- [Offline validation tests](tests/Test-LabAccessAudit.ps1)
- [Reconstructed example reports](reports/README.md)
- [Original redacted screenshot evidence](screenshots/README.md)

## Quick start: offline testing

From this project directory, with PowerShell 7:

```powershell
pwsh -NoProfile -File ./tests/Test-LabAccessAudit.ps1
```

No tenant connection, paid subscription or Graph credentials are needed for these offline tests. For live execution, follow the implementation guide using the authorized lab tenant only.

## Security and limitations

- Read-only delegated Graph queries; no directory writes or automated remediation.
- Verify tenant identity and required scopes before collecting directory data.
- No credentials or tenant-specific identifiers embedded in the files.
- Direct memberships and direct user assignments only; not an assessment of all effective permissions, roles, nested groups, Conditional Access, PIM or sign-in success.
- Lab policy compares names after validation and normalization. For production, use object IDs, explicit exceptions, robust pagination/error handling and independent testing.
- The example CSVs are reconstructed from visible results; they are not the raw original exports.

## Author

Getenet Woldu — Cloud Support | Identity & Access Management | Cloud Security

## Published Audit Logic Verification

Validated on December 23, 2026, from a fresh GitHub clone.

- Offline tests passed: 6/6
- Tests failed: 0
- Testing mode: Offline synthetic data
- Live directory changes: None
- Project files preserved: 30/30

The published offline audit logic passed all six tests.
Separate live Graph runner verification remains outstanding.

