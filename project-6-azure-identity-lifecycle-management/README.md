# Project 6 — Enterprise Identity Lifecycle Management

**Microsoft Entra ID | Microsoft Graph | PowerShell | Joiner–Mover–Leaver**

A hands-on identity and access management lab for a fictional organization, Harbor View Technologies. Built and exercised on a Microsoft Entra ID Free tenant on December 21, 2026. The project models employee onboarding, department transfers, offboarding, audit verification, and read-only inventory reporting.

## Business scenario

Harbor View Technologies needs to manage employees across four departments. New employees receive the appropriate departmental group membership. Transfers require removal from the previous department and addition to the new one. Departures require disabling accounts, revoking refresh-token/sign-in sessions and removing group memberships. IAM administrators need reproducible reports to verify the directory state and investigate discrepancies.

## Architecture

```mermaid
flowchart LR
    HR["Simulated HR lifecycle request"] --> ADMIN["Entra administrator"]
    ADMIN --> USERS["Entra ID users"]
    ADMIN --> GROUPS["Department security groups"]
    ADMIN --> AUDIT["Entra audit logs"]
    USERS --> GRAPH["Microsoft Graph (delegated read access)"]
    GROUPS --> GRAPH
    GRAPH --> PS["PowerShell inventory reporting"]
    PS --> CSV["Local CSV reports"]
    AUDIT --> REVIEW["Manual audit verification"]
    CSV --> REVIEW
```

The group model represents departmental entitlements. No downstream application assignments, Azure resource roles or production authorization tests are claimed.

## Environment and access model

- Microsoft Entra ID Free, cloud-only member identities.
- Four assigned security groups, no dynamic membership or premium governance features.
- PowerShell 7 on macOS and Microsoft Graph PowerShell SDK.
- Delegated reporting scopes: `User.Read.All`, `GroupMember.Read.All`; process-scoped connection. No directory write scope used by the reporting script.
- Lifecycle changes were performed manually in the Entra portal; inventory reporting was performed with PowerShell and Microsoft Graph.

| Department group | Initial members | Final members |
|---|---|---|
| SG-IT-Support | Alex Carter, Jordan Smith | Jordan Smith |
| SG-Engineering | Daniel Miller, James Taylor | Alex Carter, Daniel Miller, James Taylor |
| SG-Finance | Sarah Johnson, Michael Brown | Sarah Johnson |
| SG-HR | Emily Davis, Jessica Wilson | Emily Davis, Jessica Wilson |

## Implementation and validation

### 1. Joiner — Provision a new employee

Created eight fictional employees with department, job title, employee ID and company fields. Assigned each to a departmental security group.

[Employee list](screenshots/03-employee-accounts.png) · [Security groups](screenshots/02-department-security-groups.png)

### 2. Mover — Department transfer

Simulated Alex Carter's move from IT Support Analyst to Cloud Engineer. Updated department and job title, retained the employee ID, removed the old IT Support membership and added Engineering membership.

[Updated profile](screenshots/08-mover-updated-profile.png) · [Old group after removal](screenshots/09-it-support-after.png) · [New group](screenshots/10-engineering-after.png)

![Engineering group after transfer](screenshots/10-engineering-after.png)

### 3. Leaver — Secure offboarding

Simulated Michael Brown's departure from Finance. Disabled the account, invoked session revocation and removed Finance group membership. Verified successful audit entries. Disabling the account and revocation were observed; existing downstream application sessions were not independently tested.

[Disabled account](screenshots/11-leaver-disabled.png) · [Finance after removal](screenshots/12-finance-after.png) · [Offboarding audit events](screenshots/13-leaver-audit-events.png)

### 4. Audit and reconciliation

Reviewed successful user and group management events in Entra ID. Compared the final employee and group membership inventory against the expected lifecycle changes.

| Validation | Observed outcome |
|---|---|
| Employee inventory | 8 records |
| Account status | 7 enabled, 1 disabled |
| Department groups | 4 |
| Direct employee memberships | 7 |
| Alex Carter | Cloud Engineer, Engineering; not in IT Support |
| Michael Brown | Disabled; absent from all four selected groups |
| Audit records | Successful operations visible |
| CSV reports | Both created, imported and verified on the Mac |

![Verified membership CSV output](screenshots/20-membership-csv-verification.png)

### 5. Troubleshooting and reporting automation

The first group report returned 5 rows rather than 7. A comparison showed the HR group existed but was absent from the filtered list. Normalizing leading/trailing whitespace and dash characters in group names corrected the filter, recovering all four groups and seven memberships. The exact original character discrepancy was not isolated.

[Initial incomplete report](screenshots/17-incomplete-membership-report.png) · [Corrected groups](screenshots/18-corrected-group-filter.png) · [Troubleshooting record](docs/troubleshooting.md)

## Reproduce the read-only inventory

Install PowerShell 7 and the required Graph modules if not already installed:

```powershell
Install-Module Microsoft.Graph.Authentication -Scope CurrentUser
Install-Module Microsoft.Graph.Users -Scope CurrentUser
Install-Module Microsoft.Graph.Groups -Scope CurrentUser
```

From this project folder, in PowerShell:

```powershell
$tenantId = Read-Host "Enter your Entra tenant ID"
./scripts/identity-inventory.ps1 -TenantId $tenantId -OutputDirectory ./local-reports
```

Sign in to an authorized lab tenant and approve only the required scopes under the applicable consent policy. The script queries users and direct group memberships, validates group uniqueness, warns on unmatched members and unexpected employee IDs, exports CSV locally, and disconnects at the end. It does not modify the tenant. A process disconnect does not revoke previously granted app consent. Choose a new output path for repeat runs; existing files are not overwritten.

The consolidated script is a portfolio-ready adaptation of the commands executed in the lab. The individual commands were demonstrated successfully; this packaged script has not been executed end-to-end against a live tenant.

## Repository contents

- [PowerShell script](scripts/identity-inventory.ps1)
- [Employee inventory CSV](reports/employee-inventory.csv)
- [Security group membership CSV](reports/security-group-membership.csv)
- [Report provenance](reports/README.md) — CSVs are normalized reconstructions from the screenshot evidence, not the original exported bytes.
- [Screenshot evidence index](docs/evidence-index.md)
- [Troubleshooting notes](docs/troubleshooting.md)
- [GitHub upload instructions](docs/github-upload.md)

## Security and cost

The project used Entra ID Free and local reporting; no paid Azure resource deployment or premium license was required for these demonstrated tasks. Actual account-wide billing was not independently checked. The public evidence is cropped or masked, and the repository excludes local live reports, tenant IDs, account identifiers, passwords, tokens and authentication callback URLs.

## Skills demonstrated

Identity lifecycle administration, security group management, audit log interpretation, least-privilege reporting, Microsoft Graph API queries, PowerShell, CSV reporting, data reconciliation and systematic troubleshooting.

## Scope and future improvements

This is a lab, not production experience. Automated provisioning, SSO, Conditional Access, PIM, premium access reviews, nested group expansion and downstream authorization enforcement were not implemented here. Future work could add automated lifecycle requests, entitlement validation, and access review workflows.
