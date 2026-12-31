# Observed security investigation — December 30, 2026

Source: original lab terminal screenshots. Values are transcribed aggregates, not results of a new run against private evidence.

| Evidence validation | Count |
|---|---:|
| Exported files | 2 |
| Total records | 5,878 |
| Unique records | 2,939 |
| Duplicates excluded | 2,939 |
| Conflicting duplicates | 0 |
| Missing event IDs | 0 |

| Rule | Findings | Severity |
|---|---:|---|
| IAM-001 — root login | 14 | High |
| IAM-004 — IAM change | 15 | High |
| SEC-001 — security change | 3 | High |
| Total | 32 | High |

32 distinct events flagged (about 1.09% of unique events). No critical, medium or low alerts in the observed run. This is a flag rate, not a measure of accuracy.

## Root access

14 successful root logins, all 14 with MFA. All 32 flagged events involved root. Routine privileged access is a least-privilege improvement opportunity even when MFA is present.

## IAM configuration changes

| Event | Count |
|---|---:|
| AttachRolePolicy | 5 |
| AttachUserPolicy | 1 |
| CreatePolicy | 4 |
| CreatePolicyVersion | 1 |
| CreateUser | 1 |
| DetachRolePolicy | 2 |
| PutRolePolicy | 1 |
| Total | 15 |

## Network security

Three AuthorizeSecurityGroupIngress events. Review original evidence privately to determine whether access was appropriate.

## Outcome and triage

14 login successes; 18 events with no error reported. No error reported does not establish that a change was authorized or effective.

Preliminary triage completed. Authorization and change justification remain pending; these findings may reflect legitimate lab work. Confirmed incidents: undetermined. No confirmed compromise has been established. No automated remediation or live state changes were performed.

## Recommended actions

Reserve root access for root-specific tasks; use appropriately scoped administrative access; maintain MFA; verify policy and network changes against approved intent; preserve original evidence; monitor privileged activity.
