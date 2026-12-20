# Project 3 — Screenshot evidence index

Captured December 19, 2026. Opaque redactions conceal AWS account identifiers and email address; crops remove browser chrome/desktop and an unrelated chat window. Resource names, policy actions, timestamps, test results, and report metrics are retained. Repeated or incomplete setup views were excluded.

| File | Evidence |
|---|---|
| [01-lambda-function-created.png](screenshots/01-lambda-function-created.png) | Lambda function creation confirmation (initial starter code) |
| [01a-lambda-python-code.png](screenshots/01a-lambda-python-code.png) | Python/Boto3 reporter in Lambda code editor (partial source view) |
| [02-iam-readonly-policy-created.png](screenshots/02-iam-readonly-policy-created.png) | Expanded custom read-only IAM inventory policy |
| [02a-iam-lambda-role-summary.png](screenshots/02a-iam-lambda-role-summary.png) | Lambda role summary and policy-creation confirmation |
| [02b-iam-cloudwatch-logging-policy.png](screenshots/02b-iam-cloudwatch-logging-policy.png) | Lambda CloudWatch log permissions |
| [02c-iam-lambda-trust-policy.png](screenshots/02c-iam-lambda-trust-policy.png) | Lambda execution role trust relationship with Lambda service principal |
| [03-lambda-successful-test.png](screenshots/03-lambda-successful-test.png) | Successful manual Lambda test |
| [04-lambda-resource-report-logs.png](screenshots/04-lambda-resource-report-logs.png) | Manual execution log and inventory |
| [05-eventbridge-five-minute-rate.png](screenshots/05-eventbridge-five-minute-rate.png) | Five-minute fixed-rate schedule |
| [06-eventbridge-lambda-target.png](screenshots/06-eventbridge-lambda-target.png) | Lambda target selection |
| [07-eventbridge-schedule-review.png](screenshots/07-eventbridge-schedule-review.png) | Target and Scheduler execution-role review |
| [08-eventbridge-schedule-enabled.png](screenshots/08-eventbridge-schedule-enabled.png) | Enabled schedule with rate and configuration |
| [09-cloudwatch-log-group.png](screenshots/09-cloudwatch-log-group.png) | CloudWatch log group prior to retention update |
| [10-cloudwatch-log-streams.png](screenshots/10-cloudwatch-log-streams.png) | Two log streams and log-group details |
| [11-cloudwatch-scheduled-execution-history.png](screenshots/11-cloudwatch-scheduled-execution-history.png) | Two scheduled execution events |
| [12-cloudwatch-first-scheduled-report.png](screenshots/12-cloudwatch-first-scheduled-report.png) | Expanded first automated JSON report |
| [13-cloudwatch-second-scheduled-report.png](screenshots/13-cloudwatch-second-scheduled-report.png) | Expanded second automated JSON report and execution metrics |
| [14-eventbridge-schedule-disabled.png](screenshots/14-eventbridge-schedule-disabled.png) | Disabled schedule for cost control |
| [15-scheduler-execution-role.png](screenshots/15-scheduler-execution-role.png) | Scheduler execution-role summary |
| [16-scheduler-invoke-function-policy.png](screenshots/16-scheduler-invoke-function-policy.png) | Scoped Lambda invocation policy |
| [17-scheduler-trust-policy.png](screenshots/17-scheduler-trust-policy.png) | Scheduler trust policy with SourceAccount restriction |
| [18-cloudwatch-seven-day-retention.png](screenshots/18-cloudwatch-seven-day-retention.png) | Seven-day CloudWatch log retention confirmation |

Billing screenshots are retained privately and excluded from this public portfolio package.
