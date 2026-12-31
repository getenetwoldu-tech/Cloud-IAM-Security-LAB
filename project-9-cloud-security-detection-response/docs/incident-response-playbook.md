# Incident response playbook

## Workflow

Identify → validate evidence → classify severity → verify authorization → assess impact → escalate and obtain approval → perform approved containment/remediation → validate recovery and document closure.

| Rule | Detection | Recommended response |
|---|---|---|
| IAM-001 | Successful root login | Verify authorization and MFA |
| IAM-002 | Successful login without MFA | Review authentication requirements and access |
| IAM-003 | Failed login | Investigate authentication activity and patterns |
| IAM-004 | IAM configuration change or attempt | Review permissions, business need and approval |
| IAM-005 | Access key creation or attempt | Verify ownership, authorization and necessity |
| LOG-001 | CloudTrail stop/delete or attempt | Escalate and investigate logging availability |
| SEC-001 | Network or storage access change or attempt | Verify access scope and approval |

A successful root login is high priority even with MFA. Unknown MFA is not classified as missing MFA. Failed IAM/access modifications receive medium severity; logging interference without a reported error is critical and a failed attempt is high. These are lab priorities, not evidence of an attack.

## Investigation

- Root: privately review source evidence and subsequent administrative actions. Recommend separate scoped access for routine administration.
- IAM: identify affected identity, policy and scope; verify change records and escalate potential unauthorized privilege changes.
- Network/storage: verify affected resource, intended access boundaries and authorization.
- Preserve raw exports separately, restrict access, and document decisions; do not publish detailed identifiers.

## Closure

Verify authorization, assess impact, obtain approval for and complete any required remediation, validate recovery and preserve investigation records.

No live remediation is implemented in this project; these are documented response recommendations.

Reference: [AWS root user best practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/root-user-best-practices.html).
