# Cloud & Enterprise IAM Security Portfolio

**Cloud Support | Identity & Access Management | AWS | Microsoft Entra ID | Python & PowerShell Automation**

## About This Repository

This portfolio demonstrates my hands-on experience with AWS cloud infrastructure, cloud security, and enterprise identity and access management through the Per Scholas AWS re/Start program and independent technical projects.

My focus is on deploying, securing, monitoring, automating, and troubleshooting cloud environments while applying least-privilege security principles.

These projects demonstrate practical experience with AWS IAM, Microsoft Entra ID, identity lifecycle management, enterprise single sign-on (SSO), SAML 2.0, multi-factor authentication (MFA), access management, audit logging, Python, PowerShell, and Microsoft Graph.

## Completed Flagship Projects

| Project | Technologies | Status |
|---|---|---|
| [01 – AWS IAM, Least Privilege & CloudTrail](./project-1-aws-iam/) | IAM, RBAC, S3, CloudTrail, JSON | ✅ Completed |
| [02 – Harbor View: AWS Cloud Infrastructure & High Availability](./project-2-harbor-view/) | VPC, EC2, RDS, ALB, Auto Scaling, SSM, CloudWatch | ✅ Completed |
| [03 – AWS Security Resource Reporter](./project-3-aws-security-resource-reporter/) | Python, Boto3, Lambda, EventBridge Scheduler, IAM, CloudWatch Logs | ✅ Completed |
| [04 – AWS IAM Federation with Microsoft Entra ID](./project-4-aws-entra-saml-federation/) | AWS IAM, Microsoft Entra ID, SAML 2.0, SSO, STS, Least Privilege, CloudTrail | ✅ Completed |
| [06 – Enterprise Identity Lifecycle Management](./project-6-azure-identity-lifecycle-management/) | Microsoft Entra ID, Microsoft Graph, PowerShell, Joiner–Mover–Leaver, Audit Logs | ✅ Core lab completed |
| [07 – Microsoft Entra Enterprise SSO & Authentication Management](./project-7-azure-enterprise-sso/) | Microsoft Entra ID, SAML 2.0, SSO, MFA, Application Assignments, Authentication Troubleshooting | ✅ Core lab completed |
| [08 – Enterprise IAM Automation & Access Auditing](./project-8-enterprise-iam-automation/) | Microsoft Entra ID, Microsoft Graph, PowerShell, Access Auditing, Identity Governance, CSV Reporting, Automated Testing | ✅ Completed |
| [09 – Cloud Security Detection & Incident Response](./project-9-cloud-security-detection-response/) | AWS CloudTrail, IAM, Python, Security Monitoring, Incident Response, Automated Testing | ✅ Completed – Tested & Validated |

## Implementation and Validation Results

| Technical Area | Implementation and Validation |
|---|---|
| AWS IAM | Least-privilege IAM policies and restricted resource access |
| Authorization Testing | 9 out of 9 simulated IAM authorization tests passed |
| AWS Auditing | 6 CloudTrail management events investigated |
| Cloud Infrastructure | Network segmentation and highly available AWS infrastructure |
| High Availability | Application failure simulation and automated instance recovery |
| Automation | Python-based AWS resource reporting and PowerShell identity reporting |
| Identity Lifecycle | 8 employee identities and 4 departmental security groups |
| Enterprise Federation | SAML 2.0 enterprise application integration |
| Authentication | Microsoft Authenticator registration and sign-in troubleshooting |
| Application Authorization | Assigned-user access and unassigned-user denial |
| Monitoring and Auditing | AWS CloudTrail, CloudWatch, and Microsoft Entra logs |

---

## Project 01 – AWS IAM, Least Privilege & CloudTrail

[View Project Documentation](./project-1-aws-iam/)

### Objective

Implement secure AWS identity and access management controls using least-privilege permissions and validate access through security testing and audit logging.

### Implementation

- Configured AWS IAM identities and policies.
- Implemented role-based access control concepts.
- Created JSON-based permission policies.
- Applied least-privilege access to AWS resources.
- Tested allowed and denied actions.
- Reviewed CloudTrail events for security auditing.
- Used IAM policy evaluation to troubleshoot access issues.

### Validation Results

- Passed 9 out of 9 simulated IAM authorization tests.
- Investigated 6 CloudTrail management events.
- Validated restricted resource access.

### Skills Demonstrated

- AWS IAM administration
- Access management
- Least-privilege permissions
- JSON policy development
- Authentication and authorization
- Security auditing
- Access-denied troubleshooting

---

## Project 02 – Harbor View: AWS Cloud Infrastructure & High Availability

[View Project Documentation](./project-2-harbor-view/)

### Objective

Design and deploy a highly available AWS environment for a fictional enterprise while applying network security, monitoring, and operational support practices.

### Implementation

- Configured Amazon VPC networking.
- Implemented public and private network segmentation.
- Deployed Amazon EC2 instances across two Availability Zones.
- Configured Application Load Balancing.
- Implemented EC2 Auto Scaling.
- Configured Amazon RDS database connectivity.
- Used AWS Systems Manager for instance management.
- Configured CloudWatch monitoring.
- Tested application failure and recovery.

### Validation Results

- Reviewed load balancer target health.
- Simulated an Apache application service failure.
- Validated automated EC2 instance replacement.
- Confirmed healthy application targets after recovery.
- Tested private database connectivity.

### Skills Demonstrated

- Cloud infrastructure deployment
- AWS networking
- Linux administration
- Network troubleshooting
- Application availability
- Infrastructure monitoring
- Incident troubleshooting
- Fault tolerance and automated recovery

---

## Project 03 – AWS Security Resource Reporter

[View Project Documentation](./project-3-aws-security-resource-reporter/)

### Objective

Develop an automated AWS resource reporting solution to improve operational visibility and reduce manual resource inventory tasks.

### Implementation

- Developed a Python-based resource reporter.
- Used the Boto3 AWS SDK.
- Deployed the solution using AWS Lambda.
- Configured EventBridge Scheduler.
- Implemented least-privilege execution permissions.
- Reviewed execution results in CloudWatch Logs.

### Reporting Capabilities

- EC2 instance inventory and instance states.
- Amazon S3 bucket inventory.
- AWS IAM account summary information.
- Scheduled resource reporting.
- Structured JSON output.
- Execution logging and troubleshooting.

### Skills Demonstrated

- Python automation
- Boto3
- AWS Lambda
- Event-driven architecture
- IAM execution roles
- CloudWatch Logs
- Cloud operations automation
- API-based resource inventory

---

## Project 04 — AWS IAM Federation with Microsoft Entra ID

[View Project Documentation](./project-4-aws-entra-saml-federation/)

### Project Overview

Implemented secure cross-cloud identity federation between Microsoft Entra ID and AWS IAM using SAML 2.0, single sign-on and temporary role-based access.

### Implementation

- Configured Microsoft Entra enterprise SAML application.
- Established AWS IAM SAML provider and trust policy.
- Created federated EC2 read-only IAM role.
- Configured SAML claims and application assignment.
- Validated successful federated AWS console authentication.
- Enforced and verified 15-minute temporary sessions.
- Validated least-privilege permissions using IAM Policy Simulator.
- Correlated AWS CloudTrail and Entra sign-in logs.

### Validation Results

| Security Test | Result |
|---|---|
| Federated SSO | ✅ Successful |
| DescribeInstances | ✅ Allowed in simulation |
| DescribeSecurityGroups | ✅ Allowed in simulation |
| RunInstances | ✅ Denied in simulation |
| StopInstances | ✅ Denied in simulation |
| TerminateInstances | ✅ Denied in simulation |
| Temporary session | ✅ 15 minutes |
| Cross-cloud audit correlation | ✅ Verified |

### Project Evidence

- [Architecture](./project-4-aws-entra-saml-federation/architecture/architecture.md)
- [Implementation Guide](./project-4-aws-entra-saml-federation/docs/implementation-guide.md)
- [SAML Claim Mapping](./project-4-aws-entra-saml-federation/docs/saml-claim-mapping.md)
- [IAM Trust Policy](./project-4-aws-entra-saml-federation/policies/saml-role-trust-policy.json)
- [Validation Results](./project-4-aws-entra-saml-federation/reports/validation-results.md)
- [28 Sanitized Screenshots](./project-4-aws-entra-saml-federation/screenshots/)

### Skills Demonstrated

AWS IAM, Microsoft Entra ID, SAML 2.0, SSO, AWS STS, RBAC, least privilege, identity federation and security auditing.

---

## Project 06 – Enterprise Identity Lifecycle Management

[View Project Documentation](./project-6-azure-identity-lifecycle-management/)

### Objective

Implement an enterprise identity lifecycle management environment using Microsoft Entra ID and demonstrate employee access administration throughout the Joiner–Mover–Leaver lifecycle.

### Implementation

- Created eight fictional employee identities.
- Configured four departmental security groups.
- Managed employee account provisioning.
- Implemented department-based access assignments.
- Validated employee department transfers.
- Disabled an offboarded employee account.
- Initiated session revocation for the offboarded employee.
- Removed unnecessary security group memberships.
- Reviewed Microsoft Entra audit logs.
- Developed PowerShell-based identity inventory reporting using Microsoft Graph.

### Validation Results

| Control | Result |
|---|---|
| Employee identities | 8 |
| Departmental security groups | 4 |
| Enabled employee accounts | 7 |
| Disabled employee accounts | 1 |
| Final security group memberships | 7 |
| Joiner workflow | Validated |
| Mover workflow | Validated |
| Leaver workflow | Validated |
| Audit logging | Reviewed |
| Identity reporting | Developed and demonstrated |

The consolidated PowerShell inventory script requires additional end-to-end live tenant validation.

### Skills Demonstrated

- Microsoft Entra ID administration
- Enterprise identity lifecycle management
- Joiner–Mover–Leaver workflows
- User provisioning and deprovisioning
- Security group administration
- Account access management
- Session revocation
- Microsoft Graph
- PowerShell automation
- Identity auditing and troubleshooting

---

## Project 07 – Microsoft Entra Enterprise SSO & Authentication Management

[View Project Documentation](./project-7-azure-enterprise-sso/)

### Business Scenario

Harbor View Technologies requires centralized employee authentication and restricted access to an enterprise application.

The objective is to allow designated employees to authenticate through Microsoft Entra ID while preventing unassigned employees from accessing the application.

### Implementation

- Created the Harbor View Enterprise SSO application.
- Configured Microsoft Entra ID as the identity provider.
- Integrated the Microsoft Entra SAML Toolkit as the service provider.
- Configured SAML 2.0 single sign-on.
- Configured Entity ID and Assertion Consumer Service URL.
- Configured SAML sign-on URL.
- Configured SAML attributes and NameID claims.
- Configured the SAML signing certificate.
- Enabled mandatory application assignment.
- Assigned authorized employees.
- Registered Microsoft Authenticator for test users.
- Troubleshot interrupted authentication attempts.
- Validated authorized and unauthorized application access.
- Investigated Microsoft Entra sign-in and audit logs.

### Identity Federation Architecture

~~~mermaid
flowchart TD
    A[Employee Browser] --> B[Enterprise Application]
    B -->|SAML Authentication Request| C[Microsoft Entra ID]
    C --> D[User Authentication]
    D --> E[Application Assignment Check]
    E -->|Authorized| F[Signed SAML Assertion]
    F --> G[Application Access Granted]
    E -->|Not Assigned| H[Application Access Denied]
    C --> I[Sign-in Logs]
    J[IAM Administrator] --> C
    C --> K[Audit Logs]
~~~

[View Detailed SAML Architecture](./project-7-azure-enterprise-sso/architecture/saml-flow.md)

### Access Control Validation

| Employee | Application Assignment | Observed Result |
|---|---|---|
| Alex Carter | Assigned | ✅ Successful SSO |
| Daniel Miller | Assigned | ✅ Assignment verified |
| Jordan Smith | Not assigned | ✅ Access denied |

Daniel Miller's application assignment was verified through audit logs. His end-to-end SSO was not tested.

### Authentication Troubleshooting

During testing, an authorized employee experienced interrupted authentication attempts.

The investigation included:

1. Reviewing Microsoft Entra sign-in logs.
2. Reviewing authentication details.
3. Identifying a password expiration issue.
4. Completing the required account authentication setup.
5. Retesting enterprise single sign-on.
6. Confirming successful access and corresponding sign-in records.

### Unauthorized Access Testing

An unassigned employee attempted to access the enterprise application.

Microsoft Entra ID returned error `AADSTS50105`, confirming that the user was not assigned access to the application.

This test demonstrates the distinction between authentication and authorization: a user may have a valid identity but still lack permission to access a protected application.

### MFA Validation

Microsoft Authenticator registration was verified for Alex Carter and Jordan Smith.

The final application sign-in records showed a previously satisfied first-factor authentication requirement rather than evidence of a fresh MFA challenge.

MFA registration and application access validation are documented separately.

### Audit and Monitoring

Reviewed Microsoft Entra audit events related to:

- Enterprise application creation.
- Service principal configuration.
- SAML configuration updates.
- Application credential configuration.
- Application role assignments.
- Administrative changes.
- Assignment initiators and targets.
- Modified properties.

### Project Evidence

The project contains 28 sanitized screenshots documenting configuration, authentication troubleshooting, access validation, and auditing.

| Resource | Documentation |
|---|---|
| Architecture | [SAML Authentication Flow](./project-7-azure-enterprise-sso/architecture/saml-flow.md) |
| Implementation | [Implementation Guide](./project-7-azure-enterprise-sso/docs/implementation-guide.md) |
| Troubleshooting | [Authentication Troubleshooting](./project-7-azure-enterprise-sso/docs/troubleshooting.md) |
| Access Testing | [Access Validation](./project-7-azure-enterprise-sso/docs/access-validation.md) |
| Evidence | [Screenshot Evidence](./project-7-azure-enterprise-sso/screenshots/) |
| Evidence Index | [Evidence Index](./project-7-azure-enterprise-sso/docs/evidence-index.md) |
| Access Report | [Employee Access Matrix](./project-7-azure-enterprise-sso/reports/access-matrix.csv) |
| Sign-in Report | [Sign-in Validation](./project-7-azure-enterprise-sso/reports/sign-in-validation.csv) |

### Skills Demonstrated

- Enterprise single sign-on
- SAML 2.0 identity federation
- Identity provider and service provider integration
- SAML claims and certificate configuration
- Enterprise application administration
- Application access assignments
- MFA registration
- Authentication and authorization
- Sign-in troubleshooting
- Least-privilege application access
- Identity security auditing

---


## Project 08 – Enterprise IAM Automation & Access Auditing

[View Project Documentation](./project-8-enterprise-iam-automation/)

### Objective

Develop a read-only IAM auditing solution to evaluate
identity access against a defined organizational access policy.

### Implementation

- Connected to Microsoft Graph using delegated read-only permissions.
- Retrieved user inventory, security groups and direct group memberships.
- Reviewed enterprise application assignments.
- Compared expected and actual access privileges.
- Developed reusable PowerShell audit logic.
- Detected unauthorized application assignments and residual group memberships.
- Investigated false-positive findings and corrected whitespace comparison logic.
- Generated seven CSV audit reports in the original lab.
- Validated audit logic through offline automated testing.

### Validation Results

| Metric | Result |
|---|---|
| User accounts audited | 9 |
| Enabled accounts | 8 |
| Disabled accounts | 1 |
| Security groups inventoried | 4 |
| Direct group memberships reviewed | 7 |
| Enterprise application assignments reviewed | 2 |
| Corrected baseline discrepancies | 0 |
| Simulated access violations detected | 2 of 2 |
| Original CSV reports generated | 7 |
| Published offline tests passed | 6 of 6 |
| Offline tests failed | 0 |
| Live directory changes during testing | None |

### Skills Demonstrated

- Enterprise identity and access management
- Microsoft Graph API integration
- PowerShell scripting and automation
- Identity governance fundamentals
- Access auditing and discrepancy detection
- Least-privilege security
- Root cause analysis
- Security reporting and technical documentation
- Git version control and automated testing

### Project Evidence

- [Architecture](./project-8-enterprise-iam-automation/architecture/iam-audit-architecture.md)
- [Implementation Guide](./project-8-enterprise-iam-automation/docs/implementation-guide.md)
- [Evidence Index](./project-8-enterprise-iam-automation/docs/evidence-index.md)
- [PowerShell Scripts](./project-8-enterprise-iam-automation/scripts/)
- [Audit Reports](./project-8-enterprise-iam-automation/reports/)
- [Screenshot Evidence](./project-8-enterprise-iam-automation/screenshots/)
- [Automated Tests](./project-8-enterprise-iam-automation/tests/)

This non-production lab uses fictional employee identities.
The publication package includes redacted original screenshots
and reconstructed scripts and example reports.
The published offline audit tests were independently rerun
successfully on December 23, 2026. Separate verification of
the reconstructed live Graph runner remains outstanding.

---



## Project 9 — Cloud Security Detection & Incident Response

**Status:** Completed offline lab

**Technologies:** AWS CloudTrail, AWS IAM, Python, JSON, CSV, Git

Developed an offline security detection workflow to analyze
AWS CloudTrail management events, identify privileged access
activity, classify security alerts, and document incident
response recommendations.

### Validated Results

| Metric | Result |
|---|---:|
| CloudTrail records processed | 5,878 |
| Duplicate records excluded | 2,939 |
| Unique events analyzed | 2,939 |
| Observed security findings | 32 |
| Detection rules | 7 |
| Successful root logins using MFA | 14 of 14 |
| Automated tests passed | 20 of 20 |
| Edited evidence screenshots | 26 |

### Skills Demonstrated

- AWS CloudTrail log analysis
- IAM and privileged access auditing
- Python security automation
- Security alert detection and classification
- Incident response and preliminary triage
- Evidence sanitization and deduplication
- Automated testing and technical documentation

Findings represent rule-based alerts, not confirmed security
incidents. Authorization verification remains outstanding.
No live remediation was performed.

[View Complete Project 9](./project-9-cloud-security-detection-response/)

---

## Supporting AWS Security Labs

| Project | Technologies and Focus | Status |
|---|---|---|
| [AWS VPC & Network Security Hardening](./project-vpc-network-hardening/) | VPC, EC2, Security Groups, Network Security | Partially implemented |
| [Amazon S3 Storage Security](./project-storage-s3-security/) | S3, IAM, Encryption, Bucket Policies | Partially implemented |
| [AWS Encryption, KMS & Secrets Management](./project-encryption-kms-secrets/) | KMS, Secrets Manager, IAM | Sandbox restricted |

These supporting labs reinforce cloud infrastructure security, secure resource configuration, access management, and defense-in-depth concepts.

Individual project documentation includes implementation results, troubleshooting, and applicable lab limitations.

---

## Portfolio at a Glance

| Metric | Result |
|---|---|
| Flagship projects | 8 |
| Supporting AWS security labs | 3 |
| Total published project folders | 11 |
| Project 8 PowerShell offline tests | 6/6 passed |
| Project 9 Python offline tests | 20/20 passed |
| Total automated offline tests | 26/26 passed |
| Simulated IAM authorization tests | 9/9 passed |
| CloudTrail management events investigated | 6 |
| Fictional Entra ID employee identities | 8 |
| Departmental security groups | 4 |
| Project 7 evidence screenshots | 28 |
| Primary cloud platforms | AWS and Microsoft Entra ID |

---

## Technical Skills

### Identity & Access Management

- Microsoft Entra ID (Azure Active Directory)
- AWS IAM
- Enterprise Single Sign-On (SSO)
- SAML 2.0
- Multi-Factor Authentication (MFA)
- Identity Federation
- Identity Lifecycle Management
- Joiner–Mover–Leaver
- User Provisioning and Deprovisioning
- Role-Based Access Control (RBAC)
- Least-Privilege Access
- Application Assignments
- Security Group Administration
- Authentication and Authorization
- Sign-in and Audit Log Analysis

### AWS Cloud Computing

- Amazon EC2
- Amazon S3
- Amazon VPC
- Amazon RDS
- Application Load Balancer
- EC2 Auto Scaling
- AWS Lambda
- Amazon EventBridge
- AWS Systems Manager
- Amazon CloudWatch
- AWS CloudTrail
- AWS Key Management Service
- AWS Secrets Manager

### Automation and Programming

- Python
- Boto3
- PowerShell
- Microsoft Graph
- Bash
- Java
- JSON
- REST APIs
- Git and GitHub

### Cloud Support and Troubleshooting

- Linux and Windows fundamentals
- TCP/IP networking
- Network connectivity troubleshooting
- Cloud resource monitoring
- Application availability
- Access-denied troubleshooting
- Authentication failure investigation
- Log analysis
- Root cause analysis
- Technical documentation
- Incident escalation

---

## Security Principles Applied

- Least privilege
- Defense in depth
- Separation of authentication and authorization
- Role-based access control
- Secure identity lifecycle management
- Centralized authentication
- Restricted enterprise application access
- Network segmentation
- Encryption and secure storage
- Monitoring and audit logging
- Automated operational reporting
- Positive and negative security testing

## Project Documentation Standards

Projects are documented using applicable combinations of:

- Business objectives and technical requirements
- Architecture diagrams
- Implementation guides
- Configuration screenshots
- Security policies
- Automation scripts
- Testing and validation results
- Troubleshooting procedures
- Root cause analysis
- Audit evidence
- Known limitations and lessons learned

---

## Career Focus

I am developing practical experience aligned with the following roles:

- IAM Analyst
- Cloud Support Engineer
- Cloud Support Associate
- Identity and Access Management Specialist
- Access Management Analyst
- IAM Support Analyst

My goal is to help organizations maintain secure, reliable cloud environments while improving identity management, access security, operational efficiency, and troubleshooting.

## Professional Development

- B.S. Cloud Computing and Networks – Western Governors University (In Progress)
- AWS re/Start Cloud Computing Program – Per Scholas (Expected January 2027)
- Information Security Analyst Training – Correlation One
- Software Development Engineering Training – Amazon Technical Academy

## Future Portfolio Enhancements

- Conditional Access policy implementation and validation
- Privileged Identity Management (PIM)
- Identity governance and access reviews
- Automated employee provisioning
- Additional Microsoft Graph automation
- Advanced authentication and MFA troubleshooting
- SCIM provisioning and application integrations

---

## Security and Lab Disclaimer

All projects in this repository are educational, hands-on laboratory implementations and independent technical exercises.

Fictional employee identities and business environments are used for demonstration purposes.

These projects are not represented as production enterprise deployments. Results, testing limitations, and implementation scope are documented where applicable.

Sensitive credentials, passwords, private keys, and authentication secrets should never be committed to this repository.

[Security Policy](./SECURITY.md)

---

## Author

**Getenet Woldu**

Cloud Computing | Identity & Access Management | Cloud Support | AWS | Microsoft Entra ID

- [GitHub Profile](https://github.com/getenetwoldu-tech)
- [LinkedIn](https://www.linkedin.com/in/getenetwoldu-cybersecurity/)

Building practical cloud and enterprise IAM solutions through hands-on implementation, automation, security validation, and continuous learning.
