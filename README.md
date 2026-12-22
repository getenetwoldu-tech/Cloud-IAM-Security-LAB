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
| [06 – Enterprise Identity Lifecycle Management](./project-6-azure-identity-lifecycle-management/) | Microsoft Entra ID, Microsoft Graph, PowerShell, Joiner–Mover–Leaver, Audit Logs | ✅ Core lab completed |
| [07 – Microsoft Entra Enterprise SSO & Authentication Management](./project-7-azure-enterprise-sso/) | Microsoft Entra ID, SAML 2.0, SSO, MFA, Application Assignments, Authentication Troubleshooting | ✅ Core lab completed |

## Implementation and Validation Results

| Technical Area | Implementation and Validation |
|---|---|
| Identity and Access Management | Least-privilege IAM policies and restricted resource access |
| Access Control | Positive and negative authorization testing |
| Cloud Infrastructure | Network segmentation and highly available AWS infrastructure |
| High Availability | Application failure simulation and automated instance recovery |
| Automation | Python-based AWS resource reporting and PowerShell identity reporting |
| Identity Lifecycle | Employee onboarding, department transfers, and offboarding |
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
- Deployed Amazon EC2 instances.
- Configured Application Load Balancing.
- Implemented EC2 Auto Scaling.
- Configured Amazon RDS connectivity.
- Used AWS Systems Manager for instance management.
- Configured CloudWatch monitoring.
- Tested application failure and recovery.

### Validation

- Reviewed load balancer target health.
- Simulated an application service failure.
- Validated automated instance replacement.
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

```mermaid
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
