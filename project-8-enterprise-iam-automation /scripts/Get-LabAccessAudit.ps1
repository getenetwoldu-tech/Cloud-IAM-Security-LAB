function Get-LabAccessAudit {
    [CmdletBinding()]
    param(
        [Parameter(Mandatory)][AllowEmptyCollection()][object[]]$Users,
        [Parameter(Mandatory)][AllowEmptyCollection()][object[]]$Memberships,
        [Parameter(Mandatory)][AllowEmptyCollection()][object[]]$Assignments,
        [hashtable]$DepartmentGroups = @{
            'Engineering' = 'SG-Engineering'
            'Finance' = 'SG-Finance'
            'Human Resources' = 'SG-HR'
            'IT Support' = 'SG-IT-Support'
        },
        [string[]]$ApprovedAppUsers = @('Alex Carter','Daniel Miller')
    )
    foreach ($user in $Users) {
        $actualGroups = @($Memberships | Where-Object MemberId -eq $user.Id |
            ForEach-Object { ([string]$_.GroupName).Trim() } | Sort-Object -Unique)
        $expectedGroups = @()
        if ($user.AccountEnabled -and $user.Department -and $DepartmentGroups.ContainsKey($user.Department)) {
            $expectedGroups = @(([string]$DepartmentGroups[$user.Department]).Trim())
        }
        $groupMatch = ($actualGroups -join ',') -eq ($expectedGroups -join ',')
        $actualApp = $user.Id -in @($Assignments.PrincipalId)
        $expectedApp = [bool]($user.AccountEnabled -and ($user.DisplayName -in $ApprovedAppUsers))
        $appMatch = $expectedApp -eq $actualApp
        [pscustomobject]@{
            DisplayName = $user.DisplayName
            AccountEnabled = $user.AccountEnabled
            ExpectedGroup = $expectedGroups -join ','
            ActualGroup = $actualGroups -join ','
            GroupCompliant = $groupMatch
            ExpectedApp = $expectedApp
            ActualApp = $actualApp
            AppCompliant = $appMatch
            AuditStatus = if ($groupMatch -and $appMatch) { 'PASS' } else { 'REVIEW' }
        }
    }
}
