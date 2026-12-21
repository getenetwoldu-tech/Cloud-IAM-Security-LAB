#requires -Version 7.0
<#
.SYNOPSIS
Creates read-only employee and direct security-group inventory reports.
.DESCRIPTION
Designed for the fictional Harbor View Technologies Entra ID Free lab.
Uses delegated Microsoft Graph permissions; does not create, modify, or delete
directory objects. Exports locally, never overwrites existing reports.
.EXAMPLE
./scripts/identity-inventory.ps1 -TenantId (Read-Host "Entra tenant ID") -OutputDirectory ./local-reports
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory)]
    [guid]$TenantId,

    [string]$OutputDirectory = './local-reports',

    [string]$CompanyName = 'Harbor View Technologies'
)

$ErrorActionPreference = 'Stop'
$groupNames = @('SG-IT-Support', 'SG-Finance', 'SG-HR', 'SG-Engineering')
function Normalize-GroupName {
    param([string]$Name)
    $Name.Trim() -replace '\p{Pd}', '-'
}

$employeePath = Join-Path $OutputDirectory 'employee-inventory.csv'
$membershipPath = Join-Path $OutputDirectory 'security-group-membership.csv'
if ((Test-Path -LiteralPath $employeePath) -or (Test-Path -LiteralPath $membershipPath)) {
    throw 'A report already exists. Choose a new output directory to preserve previous evidence.'
}

Import-Module Microsoft.Graph.Authentication
Import-Module Microsoft.Graph.Users
Import-Module Microsoft.Graph.Groups
$connected = $false
try {
    Connect-MgGraph -TenantId $TenantId.ToString() -Scopes 'User.Read.All','GroupMember.Read.All' -ContextScope Process -NoWelcome
    $connected = $true

    $employees = @(Get-MgUser -All -Property Id,DisplayName,Department,JobTitle,AccountEnabled,EmployeeId,CompanyName |
        Where-Object { $_.CompanyName -eq $CompanyName })
    if ($employees.Count -eq 0) {
        throw 'No matching employee records. Check the tenant and company name.'
    }

    $groups = @(Get-MgGroup -All -Property Id,DisplayName,SecurityEnabled |
        Where-Object {
            $_.SecurityEnabled -and
            (Normalize-GroupName $_.DisplayName) -in $groupNames
        })

    # Validate each intended group independently; a count alone could hide duplicates.
    foreach ($name in $groupNames) {
        $matchesForName = @($groups | Where-Object { (Normalize-GroupName $_.DisplayName) -eq $name })
        if ($matchesForName.Count -ne 1) {
            throw "Expected exactly one group named $name; found $($matchesForName.Count)."
        }
    }

    $employeeById = @{}
    foreach ($employee in $employees) {
        $employeeById[$employee.Id] = $employee
        if ($employee.EmployeeId -notmatch '^EMP-\d{4}$') {
            Write-Warning "Unexpected employee ID format for $($employee.DisplayName); review source record."
        }
    }

    $groupReport = @(foreach ($group in $groups) {
        $members = Get-MgGroupMember -GroupId $group.Id -All
        foreach ($member in $members) {
            $employee = $employeeById[$member.Id]
            if (-not $employee) {
                Write-Warning "Unmatched direct member in $(Normalize-GroupName $group.DisplayName)."
            }
            [PSCustomObject]@{
                Group          = Normalize-GroupName $group.DisplayName
                EmployeeId     = $employee.EmployeeId
                DisplayName    = if ($employee) { $employee.DisplayName } else { 'Unknown or non-lab member' }
                AccountEnabled = $employee.AccountEnabled
            }
        }
    })

    $employeeReport = @($employees |
        Select-Object EmployeeId,DisplayName,Department,JobTitle,AccountEnabled |
        Sort-Object EmployeeId)
    $groupReport = @($groupReport | Sort-Object Group,DisplayName)
    if ($groupReport.Count -eq 0) {
        throw 'No direct members returned. Review the groups before exporting.'
    }

    New-Item -ItemType Directory -Path $OutputDirectory -Force | Out-Null
    $employeeReport | Export-Csv -LiteralPath $employeePath -NoClobber
    $groupReport | Export-Csv -LiteralPath $membershipPath -NoClobber

    $employeeReport | Format-Table -AutoSize
    $groupReport | Format-Table -AutoSize
    [PSCustomObject]@{
        Employees       = $employees.Count
        Enabled         = @($employees | Where-Object AccountEnabled -eq $true).Count
        Disabled        = @($employees | Where-Object AccountEnabled -eq $false).Count
        Groups          = $groups.Count
        DirectMemberships = $groupReport.Count
    } | Format-List
    Write-Host "Reports saved to $OutputDirectory"
}
finally {
    if ($connected) { Disconnect-MgGraph | Out-Null }
}
