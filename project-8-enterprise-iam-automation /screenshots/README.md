# Screenshot evidence

These PNGs are cropped and redacted copies of actual December 23, 2026 lab terminal captures. Dark rectangles conceal identifying values (including the local username/path, tenant ID and personal account display name). No terminal output was recreated. Fictional lab employee names are retained.

| Evidence | Observation |
|---|---|
| [01 – PowerShell environment](01-powershell-environment-validation.png) | PowerShell 7.7.1 and Graph modules 2.39.0 |
| [02 – Graph authentication](02-microsoft-graph-authentication.png) | Delegated session, process scope |
| [03 – User inventory](03-user-inventory.png) | Read scopes and nine accounts, including one disabled |
| [04 – Security group inventory](04-security-group-inventory.png) | Four departmental security groups |
| [05 – Group membership audit](05-group-membership-audit.png) | Seven direct user memberships |
| [06 – Enterprise application assignments](06-enterprise-application-assignments.png) | Harbor View SSO requires assignment; two direct user assignments |
| [07 – Initial audit](07-initial-access-discrepancies.png) | Two HR rows marked REVIEW before normalization |
| [08 – Root cause analysis](08-whitespace-root-cause-analysis.png) | Extra trailing ASCII space (U+0020) in actual HR group name |
| [09 – Corrected baseline](09-corrected-baseline-audit.png) | Nine accounts pass the lab policy after whitespace normalization |
| [10 – Simulated violations](10-simulated-access-violations.png) | Two synthetic findings detected without live changes |
| [11 – Standalone audit](11-standalone-audit-execution.png) | Reusable script returns nine accounts, four groups, seven memberships, two assignments and zero discrepancies |
| [12 – CSV validation](12-csv-report-validation.png) | Seven CSV reports and row counts |
| [13 – Offline validation tests](13-automated-validation-tests.png) | Six offline test cases pass |
| [14 – Prepublication checks](14-prepublication-test-and-scan.png) | Pattern-based scan checks 13 text files; fresh PowerShell process runs six passing tests |

## Scope

The baseline and assignment checks concern the defined personal lab policy, direct group memberships and direct assignments to one application. Simulated findings are local in-memory test data, not changes to the tenant. The pattern scan is a limited check, not proof that every possible secret or identifier is absent.
