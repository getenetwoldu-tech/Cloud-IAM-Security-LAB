# AWS Security Resource Reporter

**Project 3 | Hands-on AWS cloud security and operations lab | December 19, 2026**

## Overview

The goal of this lab was to automate routine resource inventory reporting using AWS Lambda and Amazon EventBridge Scheduler, while restricting the permissions used by the automation. The function collects EC2 instance counts, S3 bucket counts, and IAM account-summary metrics and writes structured JSON to Amazon CloudWatch Logs.

## Architecture

```mermaid
flowchart TD
    Scheduler["EventBridge Scheduler<br/>rate(5 minutes)"]
    SchedulerRole["Scheduler execution role<br/>lambda:InvokeFunction"]
    Lambda["AWS Lambda<br/>Python 3.13 / Boto3"]
    LambdaRole["Lambda execution role<br/>Read-only inventory + log writes"]
    EC2["EC2<br/>DescribeInstances (us-east-1)"]
    S3["S3<br/>ListAllMyBuckets"]
    IAM["IAM<br/>GetAccountSummary"]
    Logs["CloudWatch Logs<br/>JSON reports / 7-day retention"]
    Scheduler -->|assumes| SchedulerRole
    SchedulerRole -->|invokes| Lambda
    Lambda -->|uses| LambdaRole
    LambdaRole --> EC2
    LambdaRole --> S3
    LambdaRole --> IAM
    Lambda -->|writes reports| Logs
```

The schedule was enabled for testing and subsequently disabled. The Lambda execution role trusts the Lambda service principal, while the Scheduler execution role trusts EventBridge Scheduler.

## Implementation

1. Created the Lambda function `aws-security-resource-reporter` in US East (N. Virginia).
2. Configured a dedicated Lambda execution role with an inline inventory policy limited to `ec2:DescribeInstances`, `s3:ListAllMyBuckets`, and `iam:GetAccountSummary`. CloudWatch logging permissions are separate.
3. Implemented the Python/Boto3 reporter, then manually executed it with a saved test event.
4. Configured EventBridge Scheduler with a five-minute fixed rate and the Lambda function as its target. A separate Scheduler role grants `lambda:InvokeFunction` on the reporter and its qualified versions/aliases.
5. Verified the Scheduler role trusts `scheduler.amazonaws.com` and includes an `aws:SourceAccount` condition.
6. Verified multiple executions and structured reports in CloudWatch Logs.
7. Disabled the recurring schedule after validation to prevent unnecessary scheduled invocations, and changed log retention from never expire to one week.
8. Reviewed the AWS billing estimate.

## Validation results

| Check | Observed result |
|---|---|
| Manual test | Successful; report timestamp 2026-12-19 19:00:59 UTC |
| Scheduled execution 1 | Successful; report timestamp 19:16:15 UTC |
| Scheduled execution 2 | Successful; report timestamp 19:20:56 UTC |
| Running EC2 instances | 0 in us-east-1 |
| Stopped EC2 instances | 0 in us-east-1 |
| S3 buckets | 0 |
| IAM users / roles / groups | 1 / 10 / 0 in scheduled report |
| Account MFA indicator | 1 (account-level, not evidence of MFA for every IAM user) |
| Second scheduled execution | 737.56 ms duration, 738 ms billed, 128 MB configured, 114 MB max used |
| Schedule after testing | Disabled |
| CloudWatch Logs retention | 7 days |

The manual report showed 9 roles and the scheduled report showed 10. The Scheduler role creation occurred between those tests, consistent with the change in the count.

## Security and operations lessons

- Separate invocation permissions from runtime permissions.
- Grant read-only inventory actions rather than administrator access. The inventory policy uses `Resource: "*"` for account-level/list/describe actions.
- Limit log stream creation and writes to the reporter’s CloudWatch log group; the log group creation permission is broader.
- Use timestamps, structured output, and invocation metrics to validate automation.
- Disable scheduled tasks when a lab is idle and configure log retention to control unnecessary usage.

## Evidence

All images are actual AWS console screenshots from the lab with account information masked and unrelated desktop/browser UI removed.

- [Evidence index](EVIDENCE.md)
- [Read-only IAM policy](screenshots/02-iam-readonly-policy-created.png)
- [Lambda trust policy](screenshots/02c-iam-lambda-trust-policy.png)
- [Successful manual Lambda test](screenshots/03-lambda-successful-test.png)
- [Enabled schedule](screenshots/08-eventbridge-schedule-enabled.png)
- [Scheduled execution history](screenshots/11-cloudwatch-scheduled-execution-history.png)
- [Structured resource report](screenshots/13-cloudwatch-second-scheduled-report.png)
- [Disabled schedule](screenshots/14-eventbridge-schedule-disabled.png)
- [Scheduler invoke policy](screenshots/16-scheduler-invoke-function-policy.png)
- [Scheduler trust policy](screenshots/17-scheduler-trust-policy.png)
- [Seven-day log retention](screenshots/18-cloudwatch-seven-day-retention.png)

## Operational status and limitations

The recorded schedule was disabled at 11:28:40 AM Pacific time on December 19, 2026, before a lunch break. I reviewed billing and set CloudWatch retention to seven days. This was a point-in-time review, not confirmation of complete resource cleanup or zero future costs. Billing screenshots are kept private.

The report is a single-account inventory snapshot, not a complete security audit. EC2 counts apply to us-east-1, and the MFA indicator is account-level. The Scheduler trust policy has a source-account restriction; a source-ARN restriction was not present in the captured policy. Additional hardening and testing could include schedule-group-level trust restriction, nonempty inventory tests, error handling tests, multi-region reporting, and failure alerting.

## Source files and IAM policies

- [Python Lambda source](lambda_function.py) — copied from the deployed Lambda code editor.
- [Read-only inventory policy](policies/security-resource-reporter-readonly.json)
- [CloudWatch logging policy](policies/lambda-cloudwatch-logging-policy.json)
- [Lambda execution role trust policy](policies/lambda-trust-policy.json)
- [Scheduler invocation permission policy](policies/scheduler-invoke-policy.json)
- [Scheduler execution role trust policy](policies/scheduler-trust-policy.json)

The IAM policies reproduce the observed configurations with the account identifier replaced by `<ACCOUNT_ID>` wherever it occurred. Replace this placeholder with your own account ID before deployment. These are documentation templates, not a runnable infrastructure-as-code deployment.

## Reproduce and clean up

1. Create a dedicated Lambda execution role using the Lambda trust, read-only inventory, and logging policies.
2. Create a Python 3.13 Lambda function named `aws-security-resource-reporter` in `us-east-1`, attach the role, and deploy `lambda_function.py` with handler `lambda_function.lambda_handler`.
3. Run a manual test and inspect the returned JSON and CloudWatch Logs.
4. Create a separate Scheduler execution role using the Scheduler trust and invocation policy. Configure an EventBridge schedule targeting the function with an empty JSON payload and `rate(5 minutes)`.
5. Verify repeated executions in CloudWatch Logs. The lab used a 128 MB Lambda memory allocation.
6. Disable the schedule when finished and set the function log group retention to seven days. If dismantling the lab, remove the schedule, function, unused dedicated roles/policies and log group after preserving any evidence needed. Review billing separately.

The screenshots document the actual successful manual and scheduled tests; local validation checked the exported Python syntax and JSON structure, not a fresh AWS deployment.
