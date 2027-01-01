# Project 4 — AWS IAM Federation with Microsoft Entra ID

**Hands-on multi-cloud IAM lab · December 31, 2026 · Completed core validation**

## Overview

This project demonstrates how an enterprise identity can authenticate through Microsoft Entra ID and access the AWS Management Console through SAML 2.0 federation, without creating a separate AWS IAM user or distributing long-lived AWS access keys to the end user. I configured a narrowly scoped EC2 read-only role, validated permitted and restricted API actions, and correlated federated sign-ins across both cloud platforms.

**Technologies:** Microsoft Entra ID, AWS IAM, SAML 2.0, AWS STS, EC2, IAM Policy Simulator, AWS CloudTrail.

## Architecture

```mermaid
flowchart LR
    U["Assigned Entra test user"] --> M["Microsoft My Apps"]
    M --> IDP["Entra ID / SAML identity provider"]
    IDP -->|"Signed SAML assertion"| AWS["AWS SAML sign-in endpoint"]
    IAM["AWS IAM SAML provider + role trust"] --> AWS
    AWS -->|"AssumeRoleWithSAML"| STS["AWS STS temporary session"]
    STS --> ROLE["EC2 read-only role"]
    ROLE --> EC2["EC2 inventory"]
    IDP --> LOG1["Entra sign-in logs"]
    STS --> LOG2["AWS CloudTrail"]
```

[Architecture and trust boundaries](architecture/architecture.md)

## Implementation

| Step | Configuration | Evidence |
|---|---|---|
| 1 | Created the AWS enterprise application in Entra ID and configured SAML SSO. | [Enterprise application](screenshots/01-entra-enterprise-application.png), [SAML configuration](screenshots/03-basic-saml-configuration.png) |
| 2 | Used Entra federation metadata to establish the AWS IAM SAML identity provider. | [Certificate and metadata](screenshots/04-signing-certificate-and-metadata.png), [AWS provider](screenshots/05-aws-saml-provider-created.png) |
| 3 | Created an IAM role with a SAML trust relationship and attached `AmazonEC2ReadOnlyAccess`. | [Trusted entity](screenshots/06-saml-trusted-entity.png), [Trust and permissions](screenshots/09-trust-policy-and-ec2-permissions.png), [Role created](screenshots/10-iam-role-created.png) |
| 4 | Required application assignment, assigned one test user and configured AWS-specific SAML role claims. | [Properties](screenshots/11-entra-application-properties.png), [Assignment](screenshots/14-assigned-test-user.png), [Claim configuration](screenshots/16-role-claim-configuration.png) |
| 5 | Signed in through Microsoft My Apps in a separate incognito browser and reached AWS EC2. | [AWS console](screenshots/17-federated-aws-console.png), [EC2 inventory](screenshots/19-federated-ec2-instance-list.png) |
| 6 | Tested read and mutation permissions using IAM Policy Simulator. | [Results](screenshots/22-read-and-write-policy-results.png), [Expanded launch denials](screenshots/23-runinstances-resource-denials.png) |
| 7 | Correlated successful role assumptions with Microsoft Entra sign-in logs. | [CloudTrail](screenshots/25-cloudtrail-saml-assumption-history.png), [Entra sign-ins](screenshots/28-entra-successful-sign-ins.png) |

## IAM and SAML configuration

| Setting | Value |
|---|---|
| Identity provider | Microsoft Entra ID |
| Service provider | AWS Management Console |
| Protocol | SAML 2.0, IdP-initiated SSO |
| Enterprise application | Project 4 - AWS Entra SAML Federation |
| AWS SAML provider | EntraID-Project4-SAML |
| AWS IAM role | Project4-Entra-EC2-ReadOnly |
| AWS managed permissions policy | AmazonEC2ReadOnlyAccess |
| SAML audience and reply URL | `https://signin.aws.amazon.com/saml` |
| STS action | `sts:AssumeRoleWithSAML` |
| Role claim | Role ARN and SAML-provider ARN, separated by a comma |
| Role session name | `user.userprincipalname` |
| SAML session duration | `900` seconds (15 minutes) |
| Application assignment required | Yes |

The role claim was statically mapped for this single-role lab. The application assignment restricts which directory identities may access the app. The trust relationship determines who may assume the AWS role; the permissions policy determines what an assumed-role session may do.

See [sanitized trust policy](policies/saml-role-trust-policy.json) and [SAML claim mapping](docs/saml-claim-mapping.md).

## Validation results

| API action | Expected | Observed (IAM Policy Simulator) |
|---|---|---|
| `ec2:DescribeInstances` | Allow | Allowed |
| `ec2:DescribeSecurityGroups` | Allow | Allowed |
| `ec2:RunInstances` | Deny | Implicitly denied on all five evaluated resource types |
| `ec2:StopInstances` | Deny | Implicitly denied |
| `ec2:TerminateInstances` | Deny | Implicitly denied |

The federated user also successfully opened the EC2 dashboard and Instances page in Ohio (`us-east-2`), where no EC2 instances were listed. AWS Health and billing widgets showed restricted access. No live EC2 mutation was attempted; the write-action results were simulated.

![IAM read and write permission results](screenshots/22-read-and-write-policy-results.png)

## Cross-cloud audit evidence

Two Entra application sign-ins succeeded and two corresponding CloudTrail `AssumeRoleWithSAML` events were recorded. The STS logs identify the user as a SAML identity and show temporary credentials with expiration 15 minutes after each recorded assumption. UTC timestamps correlate across both services.

![CloudTrail role assumption events](screenshots/25-cloudtrail-saml-assumption-history.png)

![Entra successful sign-ins](screenshots/28-entra-successful-sign-ins.png)

For timestamps, interpretation and scope, see [validation and audit report](reports/validation-results.md).

## Security controls demonstrated

- Federated SSO and temporary role sessions instead of persistent IAM user credentials for the test identity.
- Explicit SAML provider trust and audience restriction.
- Application assignment and role-based access control.
- Read-only access scoped to the AWS-managed EC2 read-only policy.
- Positive and negative authorization testing without creating or changing instances.
- Cross-platform audit correlation with CloudTrail and Microsoft Entra sign-in logs.

## Limitations and next improvements

- This was a single-account, single-role lab; the role mapping is static, not dynamic group-to-role provisioning.
- Negative authorization tests were performed in the simulator, not through live mutating API calls. No unassigned-user sign-in or MFA enforcement test was documented.
- The AWS managed policy is broader than only the two tested read operations. For production, evaluate actual job duties and use a customer-managed policy if more precise permissions are required.
- Enforce MFA and appropriate Conditional Access, use delegated administrator roles rather than root for daily administration, monitor signing-certificate expiration, review assignments regularly, and centralize audit retention.
- No raw tokens, federation metadata exports, account IDs, tenant IDs, personal email addresses or IP addresses are intentionally included. Screenshots are cropped or irreversibly masked to retain relevant evidence.

## Repository Map

- [Implementation guide](docs/implementation-guide.md)
- [SAML claims and configuration](docs/saml-claim-mapping.md)
- [Architecture](architecture/architecture.md)
- [Trust policy template](policies/saml-role-trust-policy.json)
- [Validation and audit report](reports/validation-results.md)
- [Screenshot evidence index](screenshots/README.md)

**Status:** Core federation, role authorization and audit validation demonstrated. Production hardening and additional tests remain future work.
