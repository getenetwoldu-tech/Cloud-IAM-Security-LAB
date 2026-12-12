# Project 1: AWS IAM RBAC, Policy Auditing & Access Guardrails

**Status: Implementation partially completed — access validation and CloudTrail auditing pending**

## Project Overview

This project documents hands-on AWS Identity and Access Management (IAM) labs focused on least-privilege access, identity governance, policy auditing, and secure access to Amazon S3 resources.

## Security Skills Demonstrated

- Role-Based Access Control (RBAC)
- Attribute-Based Access Control (ABAC)
- Principle of Least Privilege
- IAM role and policy management
- Joiner-Mover-Leaver (JML) policy design
- IAM permissions boundary design
- Amazon S3 prefix-based access control
- IAM Policy Simulator configuration
- Security documentation and evidence sanitization

## AWS Services

- AWS Identity and Access Management (IAM)
- Amazon S3
- Amazon EC2
- IAM Policy Simulator
- AWS CloudTrail (planned)

## Prior RBAC Lab

Documented group-based access management using the Network-Engineers group, AmazonVPCFullAccess managed policy, and network-admin-test identity.

[View original RBAC lab notes](./project-1-aws-iam.md)

## Architecture & Evaluation Flow

The following diagram represents the intended policy evaluation workflow.

```mermaid
flowchart TD
    A[IAM Analyst] --> B[Read-Only IAM Audit]
    B --> C[Existing LabRole]
    A --> D[IAM Policy Design]
    D --> E[RBAC and ABAC Policies]
    D --> F[JML Security Guardrails]
    D --> G[S3 Least Privilege Policy]
    G --> H[LabTeamAS3Role]
    H --> I[Amazon S3 team-a Prefix]
    E --> J[IAM Policy Simulator]
    F --> J
    G --> J
    J --> K[Access Validation - Pending]
    K --> L[CloudTrail Audit - Planned]
```

## Sandbox Audit & Guardrails

During the earlier restricted sandbox lab:

- IAM policy and identity creation permissions were restricted.
- Existing LabRole and LabInstanceProfile resources were used for lab activities.
- CloudShell environment creation was restricted.
- Policy design and documentation were performed using the AWS Console and local workstation tools.

AWS account identifiers have been omitted from this README.

## IAM Policy Artifacts

| Policy | Security Objective |
|---|---|
| [Application Developer ABAC](./policies/jml_app_developer_abac.json) | Restrict EC2 start and stop actions to development-tagged resources |
| [JML Security Boundary](./policies/jml_security_boundary.json) | Define a maximum permissions ceiling |
| [JML Leaver Quarantine](./policies/jml_leaver_quarantine.json) | Model explicit deny for offboarding |
| [S3 Team A Least Privilege](./policies/s3-team-a-least-privilege.json) | Scope S3 list, read and write permissions to the team-a prefix |

The published S3 policy uses a placeholder bucket name for portability. Replace the placeholder before deploying or testing the policy in AWS.

## AWS IAM & S3 Implementation Evidence

### 1. S3 Bucket Creation

Created an Amazon S3 lab bucket in the US West (Oregon) region.

![S3 bucket creation](./evidence/s3-bucket-list.jpg)

### 2. Least-Privilege IAM Policy Design

Designed a JSON policy that scopes S3 listing to the team-a prefix and object read/write permissions to objects within that prefix.

![IAM JSON policy](./evidence/iam-policy-json-team-a-prefix.jpg)

### 3. IAM Policy Configuration

Configured a customer-managed policy named LabTeamAS3ReadWritePolicy with limited S3 permissions.

![IAM policy summary](./evidence/iam-policy-read-write-summary.jpg)

### 4. IAM Role Creation and Policy Attachment

Created LabTeamAS3Role and attached the customer-managed S3 read/write policy.

![IAM role summary](./evidence/iam-role-summary.jpg)

### 5. S3 Object Upload

Successfully uploaded a test object to the lab bucket.

This confirms object upload functionality, but does not independently verify access through the newly created IAM role.

![S3 upload status](./evidence/s3-upload-status.jpg)

### 6. IAM Policy Simulator Configuration

Configured the IAM Policy Simulator to evaluate GetObject, PutObject, and DeleteObject permissions.

Simulation results and prefix-specific access validation are pending.

![IAM policy simulator](./evidence/iam-policy-simulator.jpg)

## Expected Access-Control Results

The following outcomes represent the intended behavior of the S3 policy in isolation.

| Action | Resource Scope | Expected Result | Validation |
|---|---|---|---|
| s3:ListBucket | team-a prefix | Allow | Pending |
| s3:GetObject | team-a/* | Allow | Pending |
| s3:PutObject | team-a/* | Allow | Pending |
| s3:DeleteObject | team-a/* | Implicit deny | Pending |
| s3:GetObject | team-b/* | Implicit deny | Pending |
| s3:PutObject | team-b/* | Implicit deny | Pending |

## Implementation Status

- [x] S3 bucket creation
- [x] IAM policy design
- [x] IAM role creation
- [x] IAM policy attachment
- [x] S3 test object upload
- [x] IAM Policy Simulator configuration
- [x] GitHub implementation evidence
- [ ] Authorized access validation
- [ ] Unauthorized access validation
- [ ] CloudTrail event investigation
- [ ] Lab resource cleanup verification

## Security Lessons Learned

- Grant only the permissions required for a specific task.
- Scope access to specific resources and prefixes.
- Understand the difference between implicit and explicit deny.
- Use permissions boundaries to define maximum permissions.
- Respect restricted sandbox permissions.
- Validate access-control policies before relying on them.
- Remove sensitive identifiers and credentials from public documentation.

## IAM Analyst Interview Takeaways

- RBAC assigns permissions based on roles and responsibilities.
- ABAC uses resource and identity attributes to control access.
- An explicit deny overrides an applicable allow.
- A permissions boundary limits maximum identity permissions but does not grant permissions by itself.
- The IAM Policy Simulator supports policy evaluation before live access testing.
- CloudTrail supports investigation of AWS API activity.

## Next Steps

1. Verify authorized access to the team-a prefix.
2. Verify denial of access to the team-b prefix.
3. Validate that object deletion is not permitted.
4. Investigate relevant AWS CloudTrail events.
5. Publish sanitized validation results.
6. Verify removal of temporary lab resources.

## Author

Getenet Woldu

AWS Cloud Security | Identity and Access Management | Least Privilege | Security Auditing
