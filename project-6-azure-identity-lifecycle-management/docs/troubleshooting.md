# Troubleshooting record

| Issue | Evidence | Action and result |
|---|---|---|
| PowerShell was not installed or available in the shell | `pwsh --version` returned command not found | Installed PowerShell using Homebrew and launched it successfully. |
| Invalid tenant ID passed to Microsoft Graph | Initial connection returned an invalid tenant ID error | Collected the tenant ID using a correctly prompted variable; browser authentication succeeded. No credentials recorded here. |
| Obsolete CSV export parameter | Export warned that `-NoTypeInformation` was obsolete in the installed version | Verified import succeeded; omitted the parameter from the consolidated script. |
| HR missing in group report | [Initial report: five rows](../screenshots/17-incomplete-membership-report.png) | Compared filtered group list with all groups; HR existed but was excluded. Used `Trim()` and Unicode dash normalization before comparison; all four groups and seven memberships were retrieved. Exact underlying character was not isolated. |
| Potential employee ID formatting issue | [Employee inventory](../screenshots/16-employee-csv-verification.png) | Sarah Johnson's ID appears to have a trailing character. This was noticed during portfolio preparation, not corrected in Entra. The reusable script warns on unexpected ID formats; investigate the source record before altering it. |

The group discrepancy was addressed by changing the reporting filter rather than modifying directory objects. The corrected report is direct-membership evidence only, not proof of downstream resource access.
