# Evidence and validation index

For the original terminal evidence, see [Screenshot evidence](../screenshots/README.md).

## Observed results

| Metric | Result |
|---|---:|
| Accounts audited | 9 |
| Enabled accounts | 8 |
| Disabled accounts | 1 |
| Security groups | 4 |
| Direct group memberships | 7 |
| Direct application user assignments | 2 |
| Initial false-positive discrepancies | 2 |
| Corrected live baseline discrepancies | 0 |
| Simulated violations detected | 2 of 2 |
| Offline validation tests passed | 6 of 6 |
| CSV reports generated | 7 |

## Troubleshooting

The original audit flagged two HR accounts because the actual group display name ended in U+0020. Normalizing surrounding whitespace in the comparison resolved both false positives without changing directory configuration. The two deliberately simulated violations were an unauthorized direct application assignment and residual group membership on a disabled account. Both were detected using in-memory data.

## Release checklist

- Review actual CSV contents and code for personal identifiers, secrets and customer data.
- Confirm the six offline tests run from a clean PowerShell process.
- Review redacted screenshots before publishing.
- Keep live and simulated results separate.
- Do not claim coverage of nested memberships, directory roles, Conditional Access, PIM, or all effective access.

## Package provenance

The screenshots are original cropped/redacted captures. The code, documents and example CSVs in this package were reconstructed from the visible evidence; the original lab's test results do not establish that the reconstructed scripts have been executed successfully.
