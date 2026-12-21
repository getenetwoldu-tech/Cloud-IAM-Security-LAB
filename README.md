# Cloud & Enterprise IAM Security Portfolio

**Cloud Support | Identity & Access Management | AWS | Microsoft Entra ID | Python & PowerShell Automation**

## About This Repository

This portfolio demonstrates my hands-on experience with AWS cloud infrastructure, cloud security, and enterprise identity and access management through the Per Scholas AWS re/Start program and independent technical projects.

My focus is on deploying, securing, monitoring, automating, and troubleshooting cloud environments while applying least-privilege security principles.

The projects demonstrate practical experience with AWS IAM, Microsoft Entra ID, employee identity lifecycle management, security group administration, audit logging, Python automation, PowerShell, and Microsoft Graph.

## Completed Flagship Projects

| Project | Technologies | Status |
|---|---|---|
| [01 — AWS IAM, Least Privilege & CloudTrail](./project-1-aws-iam/) | IAM, RBAC, S3, CloudTrail, JSON | ✅ Completed |
| [02 — Harbor View: AWS Cloud Infrastructure & High Availability](./project-2-harbor-view/) | VPC, EC2, RDS, ALB, Auto Scaling, SSM, CloudWatch | ✅ Completed |
| [03 — AWS Security Resource Reporter](./project-3-aws-security-resource-reporter/) | Python, Boto3, Lambda, EventBridge Scheduler, IAM, CloudWatch Logs | ✅ Completed |
| [06 — Enterprise Identity Lifecycle Management](./project-6-azure-identity-lifecycle-management/) | Microsoft Entra ID, Microsoft Graph, PowerShell, Joiner–Mover–Leaver, Audit Logs | ✅ Core lab completed |

## Implementation and Validation Results

### Project 1 — AWS IAM, Least Privilege & CloudTrail

- Implemented custom IAM policies and resource-level permissions.
- Applied least-privilege access controls to Amazon S3.
- Passed 9 out of 9 simulated IAM authorization tests.
- Investigated and documented 6 CloudTrail management events.
- Documented policy troubleshooting and remediation.
- Recorded 23 implementation evidence screenshots.

### Project 2 — Harbor View: AWS Cloud Infrastructure & High Availability

- Deployed AWS web infrastructure across two Availability Zones.
- Configured Application Load Balancer and EC2 Auto Scaling.
- Implemented private PostgreSQL RDS database placement.
- Configured restricted security groups and AWS Systems Manager access.
- Validated automatic EC2 instance replacement following a controlled Apache service failure.
- Verified restoration of healthy load balancer targets.
- Recorded 33 implementation evidence screenshots.

### Project 3 — AWS Security Resource Reporter

- Developed an AWS Lambda function using Python and Boto3.
- Automated EC2, S3, and IAM resource inventory reporting.
- Configured recurring execution using Amazon EventBridge Scheduler.
- Implemented separate IAM execution roles with restricted permissions.
- Published structured JSON reports to CloudWatch Logs.
- Verified manual and scheduled Lambda executions.
- Configured seven-day log retention and disabled the schedule after testing for cost control.
- Recorded 22 implementation evidence screenshots.

### Project 6 — Enterprise Identity Lifecycle Management

- Provisioned 8 fictional employee identities in Microsoft Entra ID.
- Configured 4 departmental security groups.
- Implemented the Joiner–Mover–Leaver identity lifecycle.
- Simulated an employee transfer from IT Support to Engineering.
- Disabled a departing employee account, revoked sessions, and removed departmental group membership.
- Reviewed Microsoft Entra ID audit logs to verify successful administrative operations.
- Connected to Microsoft Graph using delegated read-only permissions.
- Generated employee inventory and security group membership CSV reports using PowerShell.
- Troubleshot and corrected an incomplete group membership report.
- Validated 7 enabled accounts, 1 disabled account, and 7 direct group memberships.
- Documented 21 sanitized implementation screenshots.

## Portfolio Highlights

- 4 flagship cloud and IAM projects with completed core implementations.
- 3 supporting AWS security labs.
- 99 documented implementation evidence screenshots across flagship projects.
- 9 successful simulated IAM authorization tests.
- 6 investigated CloudTrail management events.
- 8 employee identities and 4 departmental security groups.
- Joiner–Mover–Leaver identity lifecycle management.
- Multi-AZ AWS web infrastructure deployment.
- Automated cloud resource inventory and identity reporting.
- Security configuration, troubleshooting, auditing, and technical documentation.

## Supporting AWS Labs

| Lab | Technologies and Skills | Status |
|---|---|---|
| [S3 Storage Security](./project-storage-s3-security/) | Bucket policies, encryption, versioning, public access protection | Partially implemented |
| [KMS & Secrets Manager](./project-encryption-kms-secrets/) | Encryption, secrets management, IAM guardrails | Sandbox restricted |
| [VPC Network Hardening](./project-vpc-network-hardening/) | EC2, VPC, security groups, network security | Partially implemented |

## Technical Skills Demonstrated

| Category | Skills |
|---|---|
| Identity & Access Management | AWS IAM, Microsoft Entra ID, RBAC, least privilege, custom IAM policies, trust relationships |
| Identity Lifecycle Management | User provisioning, department transfers, deprovisioning, security groups, session revocation |
| Cloud Infrastructure | EC2, VPC, RDS, Application Load Balancer, Auto Scaling |
| Cloud Security | Security groups, S3 security, encryption, Secrets Manager |
| Monitoring & Auditing | CloudWatch, CloudTrail, Microsoft Entra ID audit logs, structured logging |
| Automation | Python, Boto3, Lambda, EventBridge Scheduler, Bash, PowerShell, Microsoft Graph |
| Troubleshooting | Access-denied investigation, policy validation, service recovery, group membership reconciliation |
| Documentation | Architecture diagrams, technical procedures, source code, CSV reporting, implementation evidence |

## Security and Operational Practices

- Least-privilege IAM permissions.
- Separation of service execution roles.
- Restricted network access.
- Secure credential management.
- Logging and monitoring.
- Resource lifecycle and cost awareness.
- Documentation of testing results and implementation limitations.

## Lab Scope and Future Improvements

These projects were implemented in AWS learning environments and a personal Microsoft Entra ID lab tenant rather than production environments.

Future improvements include:

- Live IAM role authorization testing.
- Infrastructure as Code using Terraform or CloudFormation.
- Automated Python unit testing.
- CloudWatch alarms and operational alerting.
- End-to-end validation of the consolidated PowerShell inventory script.
- Automated identity provisioning and deprovisioning.
- Single Sign-On (SSO) and Conditional Access.
- Privileged Identity Management (PIM).
- Identity governance and access review workflows.

## Career Focus

- AWS Cloud Support
- Identity & Access Management (IAM)
- Access Provisioning
- Cloud Security
- Cloud Infrastructure Operations

## Author

**Getenet Woldu**

Per Scholas AWS re/Start | Cloud Computing & Networks

- [GitHub Profile](https://github.com/getenetwoldu-tech)
- [LinkedIn](https://www.linkedin.com/in/getenetwoldu-cybersecurity)
