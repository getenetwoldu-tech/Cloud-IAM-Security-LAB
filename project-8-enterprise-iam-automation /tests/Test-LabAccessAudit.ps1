$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot '../scripts/Get-LabAccessAudit.ps1')
$users = @(
 [pscustomobject]@{Id='1001'; DisplayName='Alex Carter'; Department='Engineering'; AccountEnabled=$true}
 [pscustomobject]@{Id='1002'; DisplayName='Daniel Miller'; Department='Engineering'; AccountEnabled=$true}
 [pscustomobject]@{Id='1003'; DisplayName='Emily Davis'; Department='Human Resources'; AccountEnabled=$true}
 [pscustomobject]@{Id='1004'; DisplayName='Jordan Smith'; Department='IT Support'; AccountEnabled=$true}
 [pscustomobject]@{Id='1005'; DisplayName='Michael Brown'; Department='Finance'; AccountEnabled=$false}
)
$memberships = @(
 [pscustomobject]@{MemberId='1001'; GroupName='SG-Engineering'}
 [pscustomobject]@{MemberId='1002'; GroupName='SG-Engineering'}
 [pscustomobject]@{MemberId='1003'; GroupName='SG-HR '}
 [pscustomobject]@{MemberId='1004'; GroupName='SG-IT-Support'}
)
$assignments = @(
 [pscustomobject]@{PrincipalId='1001'}
 [pscustomobject]@{PrincipalId='1002'}
)
$script:passed = 0
function Assert-Test([string]$Name, [bool]$Condition) {
    if (-not $Condition) { throw "FAIL: $Name" }
    $script:passed++
    Write-Host "PASS: $Name" -ForegroundColor Green
}
function Find-Review($MembershipData, $AssignmentData) {
    @(Get-LabAccessAudit -Users $users -Memberships $MembershipData -Assignments $AssignmentData |
        Where-Object AuditStatus -eq 'REVIEW')
}
$baseline = @(Get-LabAccessAudit -Users $users -Memberships $memberships -Assignments $assignments)
Assert-Test 'Valid baseline' ($baseline.Count -eq 5 -and @($baseline | Where-Object AuditStatus -ne 'PASS').Count -eq 0)
$hr = $baseline | Where-Object DisplayName -eq 'Emily Davis'
Assert-Test 'HR whitespace normalization' ($hr.GroupCompliant -and $hr.ActualGroup -eq 'SG-HR')
$review = @(Find-Review $memberships ($assignments + [pscustomobject]@{PrincipalId='1004'}))
Assert-Test 'Unauthorized application assignment' ($review.Count -eq 1 -and $review[0].DisplayName -eq 'Jordan Smith' -and -not $review[0].AppCompliant)
$review = @(Find-Review ($memberships + [pscustomobject]@{MemberId='1005';GroupName='SG-Finance'}) $assignments)
Assert-Test 'Disabled account retaining group membership' ($review.Count -eq 1 -and $review[0].DisplayName -eq 'Michael Brown' -and -not $review[0].GroupCompliant)
$review = @(Find-Review @($memberships | Where-Object MemberId -ne '1003') $assignments)
Assert-Test 'Missing required security group' ($review.Count -eq 1 -and $review[0].DisplayName -eq 'Emily Davis' -and -not $review[0].GroupCompliant)
$review = @(Find-Review $memberships @($assignments | Where-Object PrincipalId -ne '1002'))
Assert-Test 'Missing approved application assignment' ($review.Count -eq 1 -and $review[0].DisplayName -eq 'Daniel Miller' -and -not $review[0].AppCompliant)
Write-Host "Tests passed: $script:passed/6"
Write-Host 'Tests failed: 0'
Write-Host 'Mode: Offline synthetic data; no live directory changes.'
