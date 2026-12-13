
# Project 1: AWS IAM RBAC, Policy Auditing & Access Guardrails

**Author:** Getenet Woldu

**Status:** Implementation, IAM policy simulation, and CloudTrail auditing completed.

**Completion Date:** December 13, 2026

**Project Type:** Hands-on Cloud Security and Identity & Access Management Lab

## Project Overview

This project demonstrates hands-on AWS Identity and Access Management (IAM), least-privilege access, Role-Based Access Control (RBAC), policy troubleshooting, and security auditing using AWS CloudTrail.

The objective was to design, implement, and validate restricted access to Amazon S3 resources while documenting authorization decisions and administrative configuration changes.

The lab simulates an enterprise environment in which Team A requires read and write access to its own resources without receiving unnecessary permissions or access to Team B resources.

## Project Results

| Metric | Result |
|---|---|
| IAM roles implemented | 1 |
| Customer-managed IAM policies implemented | 1 |
| S3 buckets created | 1 |
| IAM policy versions created | 2 |
| Authorization scenarios passed | 9/9 |
| CloudTrail management events reviewed | 6 |
| Evidence screenshots | 23 |

## Security Skills Demonstrated

- Role-Based Access Control (RBAC)
- Principle of Least Privilege
- IAM role and policy management
- Amazon S3 prefix-based access control
- IAM policy troubleshooting
- IAM policy version management
- Authorization testing
- Implicit and explicit deny concepts
- AWS CloudTrail event analysis
- Security audit documentation
- Multi-Factor Authentication (MFA)
- Encryption at rest
- Security findings and remediation
- Sensitive information redaction
- Attribute-Based Access Control (ABAC) policy design
- Joiner-Mover-Leaver (JML) policy design
- IAM permissions boundary design

## Technologies and Tools

| Technology | Purpose |
|---|---|
| AWS IAM | Identity and permission management |
| Amazon S3 | Secure object storage |
| IAM Policy Simulator | Authorization validation |
| AWS CloudTrail | Administrative activity auditing |
| JSON | IAM policy development and event analysis |
| GitHub | Technical documentation and evidence management |

## Business Scenario

An organization uses a shared S3 bucket to store files for multiple teams.

Team A requires permission to:

- List objects within its assigned prefix.
- Read objects within its assigned prefix.
- Upload objects within its assigned prefix.

Team A must not be permitted to:

- Access Team B objects.
- List Team B objects.
- List the bucket without an authorized prefix.
- Delete objects.

The objective is to reduce excessive permissions and enforce separation between teams.

## Architecture and Authorization Flow

```mermaid
flowchart TD
    A[Team A Identity] --> B[IAM Role]
    B --> C[Least-Privilege IAM Policy]
    C --> D{Authorization Evaluation}
    D -->|Allowed| E[Team A S3 Prefix]
    D -->|Implicit Deny| F[Team B S3 Prefix]
    D -->|Implicit Deny| G[Object Deletion]
    H[AWS IAM Policy Simulator] -. Evaluates policy .-> C
    I[Administrative Configuration Changes] --> J[AWS CloudTrail Event History]
```

The architecture separates identity-based authorization from administrative activity auditing.

## IAM Role and Policy Configuration

| Component | Configuration |
|---|---|
| IAM Role | LabTeamAS3Role |
| IAM Policy | LabTeamAS3ReadWritePolicy |
| Policy Type | Customer-managed |
| S3 Region | us-west-2 |
| Authorized Prefix | team-a/ |
| Unauthorized Prefix | team-b/ |
| Default Encryption | SSE-S3 / AES256 |
| Final Policy Version | v2 |

## IAM Policy Artifacts

The policy directory contains JSON policy artifacts covering least-privilege access and additional identity governance design exercises.

- [S3 Team A Least-Privilege Policy](policies/s3-team-a-least-privilege.json)
- [All IAM Policy Artifacts](policies/)
- [Previous IAM RBAC Lab](project-1-aws-iam.md)

Additional policy design exercises cover:

- Application Developer ABAC
- Joiner-Mover-Leaver security boundaries
- Leaver quarantine policies
- IAM permissions guardrails

These additional artifacts represent security design exercises rather than validated deployments in this lab.

The published S3 policy template uses a placeholder bucket name for reuse. The deployed policy was updated to reference the actual lab bucket.

## Least-Privilege Access Design

The customer-managed IAM policy grants the minimum permissions required for Team A's assigned responsibilities.

| Permission | Resource Scope |
|---|---|
| s3:ListBucket | Bucket with authorized prefix condition |
| s3:GetObject | team-a/* |
| s3:PutObject | team-a/* |

The policy does not grant object deletion or access to Team B resources.

The s3:prefix condition restricts bucket listing to the intended Team A prefix.

## AWS Implementation

### Step 1: Create and Configure Amazon S3

- Created an S3 bucket in the us-west-2 region.
- Configured default server-side encryption using AES256.
- Uploaded a test object during initial setup.

### Step 2: Create a Customer-Managed IAM Policy

- Defined authorized S3 actions.
- Restricted object access to the Team A prefix.
- Configured a prefix condition for bucket listing.
- Excluded unnecessary permissions.

### Step 3: Create and Configure an IAM Role

- Created LabTeamAS3Role.
- Attached LabTeamAS3ReadWritePolicy.
- Reviewed role and policy configuration.

### Step 4: Validate Authorization

- Selected the IAM role in the IAM Policy Simulator.
- Tested authorized and unauthorized S3 actions.
- Evaluated bucket listing with different prefix conditions.
- Documented all authorization decisions.

### Step 5: Review CloudTrail Events

- Investigated S3 bucket creation.
- Reviewed bucket encryption configuration.
- Investigated IAM policy and role creation.
- Verified policy attachment.
- Reviewed the policy version update.

## AWS Implementation Evidence

| Evidence | Screenshot |
|---|---|
| S3 bucket creation | [View Evidence](evidence/s3-bucket-list.jpg) |
| S3 test object upload | [View Evidence](evidence/s3-upload-status.jpg) |
| IAM role configuration | [View Evidence](evidence/iam-role-summary.jpg) |
| IAM policy permissions | [View Evidence](evidence/iam-policy-read-write-summary.jpg) |
| IAM policy JSON | [View Evidence](evidence/iam-policy-json-team-a-prefix.jpg) |
| IAM Policy Simulator setup | [View Evidence](evidence/iam-policy-simulator.jpg) |

## IAM Access-Control Validation

The IAM Policy Simulator was used to evaluate the LabTeamAS3Role role and its attached customer-managed IAM policy.

### Authorization Test Results

| Action | Resource or Prefix | Expected | Actual | Status |
|---|---|---|---|---|
| s3:GetObject | team-a/test.txt | Allow | Allow | PASS |
| s3:PutObject | team-a/test.txt | Allow | Allow | PASS |
| s3:DeleteObject | team-a/test.txt | Deny | Deny | PASS |
| s3:GetObject | team-b/test.txt | Deny | Deny | PASS |
| s3:PutObject | team-b/test.txt | Deny | Deny | PASS |
| s3:DeleteObject | team-b/test.txt | Deny | Deny | PASS |
| s3:ListBucket | team-a/ | Allow | Allow | PASS |
| s3:ListBucket | team-b/ | Deny | Deny | PASS |
| s3:ListBucket | No prefix | Deny | Deny | PASS |

**Final Result: 9 out of 9 simulated authorization tests passed.**

### Team A Access Validation

Team A was permitted to read and write objects within its assigned prefix.

Object deletion was denied because no applicable Allow statement granted that permission.

![Team A Authorization Results](evidence/iam-simulator-team-a-results.png)

### Team B Access Validation

The Team A role was denied permission to read, write, or delete objects within the Team B prefix.

![Team B Authorization Results](evidence/iam-simulator-team-b-results.png)

### Bucket Listing Validation

| Scenario | Result | Evidence |
|---|---|---|
| Team A prefix | Allowed | [View Evidence](evidence/iam-simulator-team-a-listbucket.png) |
| Team B prefix | Implicit Deny | [View Evidence](evidence/iam-simulator-team-b-listbucket.png) |
| No prefix | Implicit Deny | [View Evidence](evidence/iam-simulator-listbucket-no-prefix.png) |

These simulation results matched the intended least-privilege access requirements.

## CloudTrail Security Auditing

AWS CloudTrail Event History was reviewed to investigate administrative changes performed during the lab.

The investigation focused on identifying:

- The identity performing each action.
- The AWS service receiving the request.
- The event name and timestamp.
- The affected resource.
- The AWS region.
- MFA authentication status.
- Configuration changes and policy version history.

### CloudTrail Management Event Timeline

All timestamps are in UTC.

| Event | Timestamp | Region | Finding |
|---|---|---|---|
| CreateBucket | 2026-12-11 04:31:10 | us-west-2 | S3 bucket created |
| PutBucketEncryption | 2026-12-11 04:31:11 | us-west-2 | AES256 encryption configured |
| CreatePolicy | 2026-12-11 04:38:44 | us-east-1 | IAM policy created |
| CreateRole | 2026-12-11 04:41:13 | us-east-1 | IAM role created |
| AttachRolePolicy | 2026-12-11 04:41:14 | us-east-1 | Policy attached to role |
| CreatePolicyVersion | 2026-12-12 21:42:04 | us-east-1 | Version v2 created and set as default |

### CloudTrail Audit Evidence

| Management Event | Identity Evidence | Event Details |
|---|---|---|
| CreateBucket | [Identity](evidence/cloudtrail-create-bucket-identity_1.png) | [Details](evidence/cloudtrail-create-bucket-details_2.png) |
| PutBucketEncryption | [Identity](evidence/cloudtrail-put-bucket-encryption-identity_1.png) | [Details](evidence/cloudtrail-put-bucket-encryption-details_2.png) |
| CreatePolicy | [Identity](evidence/cloudtrail-create-policy-identity_1.png) | [Details](evidence/cloudtrail-create-policy-details_2.png) |
| CreateRole | [Identity](evidence/cloudtrail-create-role-identity_1.png) | [Details](evidence/cloudtrail-create-role-details_2.png) |
| AttachRolePolicy | [Identity](evidence/cloudtrail-attach-role-policy-json_1.png) | [Details](evidence/cloudtrail-attach-role-policy_2.png) |
| CreatePolicyVersion | [Identity](evidence/cloudtrail-create-policy-version-identity_1.png) | [Details](evidence/cloudtrail-create-policy-version-details_2.png) |

**Audit Result:** Six CloudTrail management events were reviewed and documented.

## Security Findings and Recommendations

### Finding 1: Root Account Usage

**Observation:** CloudTrail records identified the AWS root account as the identity performing administrative configuration changes.

**Risk:** Routine root account usage introduces unnecessary privileged-access exposure.

**Existing Control:** MFA authentication was recorded as true.

**Recommendation:** Reserve root account access for tasks that specifically require it. Use appropriate administrative identities, temporary credentials, and MFA for routine administration.

### Finding 2: Cross-Team Resource Access

**Observation:** The Team A IAM role required access to its own resources without access to Team B resources.

**Control:** Scoped IAM permissions to the Team A object prefix.

**Validation:** All three simulated Team B object operations were denied.

### Finding 3: Unnecessary Object Deletion

**Observation:** Team A did not require object deletion permissions.

**Control:** Excluded s3:DeleteObject from the allowed actions.

**Validation:** Simulated object deletion was denied.

### Finding 4: Unrestricted Bucket Listing

**Observation:** Unrestricted bucket listing could disclose object names outside Team A's authorized scope.

**Control:** Applied the s3:prefix condition to bucket listing.

**Validation:** Team B listing and listing without a prefix were denied during simulation.

### Finding 5: Encryption at Rest

**Observation:** The PutBucketEncryption management event recorded an AES256 encryption configuration.

**Control:** Default server-side encryption using Amazon S3-managed keys (SSE-S3).

### Finding 6: Security Auditability

**Observation:** IAM and S3 administrative changes were recorded in CloudTrail Event History.

**Control:** Reviewed event identity, timestamps, resources, and configuration changes.

**Recommendation:** For production environments, implement appropriate ongoing audit logging, retention, monitoring, and alerting.

## Troubleshooting and Remediation

### Problem

The initial IAM policy contained a placeholder bucket name that did not match the deployed S3 bucket.

### Root Cause

The resource ARN in the IAM policy did not reference the intended deployed resource.

### Investigation

- Reviewed the IAM policy JSON.
- Examined the resource ARN.
- Compared the ARN with the actual S3 bucket.
- Identified the incorrect resource reference.

### Remediation

1. Replaced the placeholder with the actual deployed bucket name.
2. Created a new IAM policy version.
3. Set version v2 as the default policy version.
4. Repeated the IAM Policy Simulator tests.
5. Reviewed the CreatePolicyVersion CloudTrail event.
6. Documented the corrected authorization results.

### Policy Version History

| Version | Description |
|---|---|
| v1 | Initial customer-managed IAM policy |
| v2 | Corrected resource reference and default policy version |

### Final Outcome

All nine simulated authorization scenarios matched the expected least-privilege access requirements.

This exercise demonstrated the importance of resource ARN accuracy, policy troubleshooting, controlled configuration changes, and authorization validation.

## Security Lessons Learned

- Grant only the permissions necessary for assigned responsibilities.
- Restrict permissions to specific resources and prefixes.
- Understand the difference between authentication and authorization.
- Understand implicit deny and explicit deny.
- Validate policy behavior before relying on access controls.
- Review resource ARNs during troubleshooting.
- Use IAM policy versioning to manage policy changes.
- Review CloudTrail records to establish administrative accountability.
- Avoid routine use of the AWS root account.
- Protect sensitive information in public technical documentation.
- Distinguish policy simulation from live authorization testing.

## IAM Analyst Interview Takeaways

### How does this project demonstrate RBAC?

Access permissions were assigned through an IAM role representing Team A's responsibilities.

### How did you implement least privilege?

I limited the IAM policy to required S3 actions and authorized resource prefixes instead of granting unrestricted S3 access.

### How did you validate unauthorized access?

I used the IAM Policy Simulator to test cross-team access, object deletion, and unrestricted bucket listing. The simulated requests were denied as expected.

### How did you troubleshoot an IAM permission issue?

I reviewed the IAM policy resource ARN, identified a placeholder bucket name, corrected the resource reference, created policy version v2, and repeated the authorization tests.

### How did you use CloudTrail?

I investigated six management events to identify the actor, timestamp, affected resources, and administrative configuration changes.

## Implementation Status

- [x] S3 bucket creation
- [x] Default S3 encryption configuration
- [x] IAM policy development
- [x] IAM role creation
- [x] IAM policy attachment
- [x] S3 test object upload
- [x] IAM Policy Simulator configuration
- [x] Authorized access simulation
- [x] Unauthorized access simulation
- [x] IAM policy troubleshooting
- [x] IAM policy version update
- [x] CloudTrail management-event investigation
- [x] Security findings documentation
- [x] GitHub evidence collection
- [ ] Lab resource cleanup verification

## Scope and Limitations

Authorization validation was performed using the IAM Policy Simulator rather than live S3 requests through an assumed-role session.

The initial S3 test object upload was part of resource setup and does not constitute live Team A role authorization testing.

The prefix values used for ListBucket simulations are documented as test inputs but are not expanded in the captured screenshots.

CloudTrail investigation used management events available through Event History.

Dedicated trail configuration, S3 object-level data-event logging, and continuous monitoring were outside the scope of this implementation.

Additional ABAC, JML, and permissions-boundary artifacts represent security design exercises rather than validated deployments.

## Evidence Repository

All implementation, authorization simulation, and CloudTrail audit screenshots are organized in the evidence directory.

[View All Project Evidence](evidence/)

[View IAM Policy Artifacts](policies/)

Evidence screenshots were selected and redacted for public documentation.

## Future Improvements

- Validate permissions through a live assumed-role session.
- Implement AWS IAM Identity Center.
- Evaluate policies using IAM Access Analyzer.
- Configure dedicated CloudTrail logging.
- Enable appropriate S3 data-event auditing.
- Create security alerts using Amazon EventBridge.
- Automate IAM configuration using infrastructure as code.
- Develop additional identity governance and access-review workflows.

## References

- [AWS IAM Documentation](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html)
- [AWS IAM Security Best Practices](https://aws.amazon.com/iam/resources/best-practices/)
- [AWS IAM Policy Simulator](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_testing-policies.html)
- [AWS CloudTrail Event History](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html)
- [Amazon S3 Documentation](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html)

---

## Author

**Getenet Woldu**

Cybersecurity | Identity and Access Management | Cloud Security | GRC

[GitHub Profile](https://github.com/getenetwoldu-tech)
