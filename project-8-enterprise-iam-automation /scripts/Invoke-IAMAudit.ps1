[CmdletBinding()]
param(
    [Parameter(Mandatory)][string]$TenantId,
    [string]$ApplicationName = 'Harbor View – Enterprise SSO'
)
$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'Get-LabAccessAudit.ps1')
$context = Get-MgContext
if (-not $context -or $context.TenantId -ne $TenantId -or $context.AuthType -ne 'Delegated') {
    throw 'Connect to the intended lab tenant with delegated permissions first.'
}
foreach ($scope in @('User.Read.All','GroupMember.Read.All','Application.Read.All')) {
    if ($scope -notin $context.Scopes) { throw "Missing permission: $scope" }
}
$departmentGroups = @{
    'Engineering' = 'SG-Engineering'
    'Finance' = 'SG-Finance'
    'Human Resources' = 'SG-HR'
    'IT Support' = 'SG-IT-Support'
}
$approvedAppUsers = @('Alex Carter','Daniel Miller')
$users = @(Get-MgUser -All -Property Id,DisplayName,Department,AccountEnabled,UserType)
$groups = @(Get-MgGroup -All -Property Id,DisplayName,SecurityEnabled,MailEnabled)
if ($users.Count -eq 0) { throw 'No users returned.' }
foreach ($name in $departmentGroups.Values) {
    $matches = @($groups | Where-Object { $_.DisplayName.Trim() -eq $name })
    if ($matches.Count -ne 1 -or -not $matches[0].SecurityEnabled) {
        throw "Missing or ambiguous security group: $name"
    }
}
foreach ($name in $approvedAppUsers) {
    if (@($users | Where-Object DisplayName -eq $name).Count -ne 1) {
        throw "Missing or ambiguous approved user: $name"
    }
}
$memberships = @(foreach ($group in $groups) {
    foreach ($member in (Get-MgGroupMember -GroupId $group.Id -All)) {
        $user = $users | Where-Object Id -eq $member.Id
        if (-not $user) { throw 'Non-user or unresolved group member requires review.' }
        [pscustomobject]@{
            GroupName = $group.DisplayName
            MemberId = $member.Id
            DisplayName = $user.DisplayName
            Department = $user.Department
            AccountEnabled = $user.AccountEnabled
        }
    }
})
# Local exact-name matching avoids interpolating user input into a Graph filter.
$app = @(Get-MgServicePrincipal -All -Property Id,DisplayName,AccountEnabled,AppRoleAssignmentRequired |
    Where-Object DisplayName -eq $ApplicationName)
if ($app.Count -ne 1) { throw 'Enterprise application missing or ambiguous. Verify its exact display name.' }
if (-not $app[0].AccountEnabled -or -not $app[0].AppRoleAssignmentRequired) {
    throw 'Enterprise application security configuration requires review.'
}
$assignments = @(Get-MgServicePrincipalAppRoleAssignedTo -ServicePrincipalId $app[0].Id -All)
if (@($assignments | Where-Object {
    $_.PrincipalType -ne 'User' -or $_.PrincipalId -notin $users.Id
}).Count -gt 0) { throw 'Non-user or unresolved application assignment requires review.' }
$audit = @(Get-LabAccessAudit -Users $users -Memberships $memberships -Assignments $assignments -DepartmentGroups $departmentGroups -ApprovedAppUsers $approvedAppUsers)
[pscustomobject]@{
    RunUtc = (Get-Date).ToUniversalTime()
    Users = $users
    Groups = $groups
    Memberships = $memberships
    Assignments = $assignments
    Audit = $audit
    Violations = @($audit | Where-Object AuditStatus -eq 'REVIEW')
}
