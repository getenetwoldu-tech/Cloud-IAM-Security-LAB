# Implementation guide

The source files in this package reconstruct the observed lab workflow; they must be validated locally. The accompanying screenshots document the original lab execution.

## 1. Requirements

PowerShell 7, an authorized personal Microsoft Entra lab tenant for live checks, and the Microsoft Graph Authentication, Users, Groups and Applications modules. Offline tests do not require Graph or sign-in. The original screenshots show PowerShell 7.7.1 and Graph module version 2.39.0.

## 2. Run offline tests

From the project root:

```powershell
pwsh -NoProfile -File ./tests/Test-LabAccessAudit.ps1
```

The six checks should pass; an assertion failure terminates the script. Do not claim the reconstructed implementation is validated until you run it.

## 3. Connect to the intended tenant

If the modules are not already installed, install the required modules in your current user scope. Do not start a subscription or enter billing details to run the offline tests.

```powershell
$tenant = Read-Host 'Enter your lab tenant ID'
Connect-MgGraph -TenantId $tenant -Scopes 'User.Read.All','GroupMember.Read.All','Application.Read.All' -ContextScope Process
```

Only consent in your authorized lab. These are directory-wide read permissions; do not grant them in an employer or school tenant without approval.

## 4. Execute the read-only audit

```powershell
$appName = Read-Host 'Exact Harbor View enterprise application display name'
$result = & ./scripts/Invoke-IAMAudit.ps1 -TenantId $tenant -ApplicationName $appName
$result.Audit | Format-Table -AutoSize
$result.Violations | Format-Table -AutoSize
```

If the runner stops on an ambiguous object, unsupported principal or missing scope, investigate rather than overriding the check. The default policy is specific to the original fictional employee lab.

## 5. Export locally

Keep fresh exports outside the public repository until you review them.

```powershell
$out = Join-Path $HOME 'Downloads/iam-audit-private'
New-Item -ItemType Directory -Path $out -Force | Out-Null
$result.Audit | Export-Csv (Join-Path $out 'access-compliance-audit.csv')
$result.Users | Select-Object DisplayName,Department,AccountEnabled,UserType |
  Export-Csv (Join-Path $out 'user-inventory.csv')
$result.Groups | Select-Object DisplayName,SecurityEnabled,MailEnabled |
  Export-Csv (Join-Path $out 'security-group-inventory.csv')
$result.Memberships | Select-Object GroupName,DisplayName,Department,AccountEnabled |
  Export-Csv (Join-Path $out 'group-membership-audit.csv')
$result.Assignments | Select-Object PrincipalDisplayName,PrincipalType |
  Export-Csv (Join-Path $out 'application-access-audit.csv')
```

The example reports shipped with the repository are transcribed from the original screenshots, not live exports from this reconstructed runner. The simulation examples are offline data only.

## 6. Disconnect

```powershell
Disconnect-MgGraph | Out-Null
```

## Publication checklist

Review all files for account information, tenant-specific IDs, secrets, tokens and personal names. Retain only synthetic identities and sanitized evidence. Run offline tests again after changes. Avoid claiming nested membership, directory role, PIM or effective access coverage.
