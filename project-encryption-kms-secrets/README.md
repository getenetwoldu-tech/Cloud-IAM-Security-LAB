
# AWS KMS & Secrets Manager Security Lab

**Supporting AWS Lab | IAM Troubleshooting | Encryption | Secrets Management**

**Status:** Sandbox restricted — partial implementation and documented permission investigation.

## Project Overview

This lab explores AWS encryption and secrets management while demonstrating how IAM permissions and sandbox restrictions affect security-related operations.

The objective was to explore customer-managed encryption keys using AWS Key Management Service (KMS) and secure credential storage using AWS Secrets Manager.

## Technologies Used

- AWS Key Management Service (KMS)
- AWS Secrets Manager
- AWS Identity and Access Management (IAM)
- AWS Management Console

## Lab Objectives and Results

| Objective | Result |
|---|---|
| Explore customer-managed KMS keys | Completed exploration |
| Create a customer-managed KMS key | Access denied |
| Identify required IAM permission | Identified kms:CreateKey |
| Explore Secrets Manager configuration | Completed exploration |
| Select the default AWS-managed encryption key | Completed |
| Validate secret creation and retrieval | Not verified |
| Test authorized and unauthorized secret access | Future improvement |

## IAM Troubleshooting Case Study

### Situation

While attempting to create a customer-managed KMS key in an AWS sandbox environment, I encountered an AccessDeniedException.

### Investigation

- Reviewed the error message returned by AWS.
- Identified the required kms:CreateKey permission.
- Recognized that the sandbox identity was not authorized to perform the requested operation.
- Documented the permission restriction without attempting to bypass the sandbox security controls.

### Result

The KMS key creation operation was denied. No successful customer-managed key creation was validated.

This exercise demonstrated the importance of understanding IAM authorization, service permissions, and environment restrictions when troubleshooting AWS operations.

## Implementation Evidence

![Redacted AWS KMS AccessDeniedException](./kms-review-keys.png)

*Figure 1: KMS key creation denied during the sandbox lab. Account and identity information were redacted in the documented evidence.*

## AWS Secrets Manager Exploration

- Explored key-value secret configuration.
- Selected the default AWS-managed encryption key.
- Reviewed secure credential storage concepts.
- Recognized the importance of avoiding hardcoded credentials in application source code.

Successful secret creation, retrieval, rotation, and permission testing were not verified in this lab.

## Security Lessons Learned

- Apply the principle of least privilege.
- Investigate authorization errors before requesting additional permissions.
- Respect IAM and sandbox restrictions.
- Avoid hardcoding passwords and access keys.
- Protect credentials and sensitive identifiers in documentation.
- Distinguish configured security controls from validated outcomes.

## Skills Demonstrated

| Area | Skills |
|---|---|
| IAM | Permission analysis and access-denied investigation |
| Encryption | KMS key management concepts |
| Secrets Management | Credential storage and encryption configuration concepts |
| Cloud Support | Error interpretation and documentation |
| Security | Least privilege and security governance awareness |

## Future Improvements

- Create a customer-managed KMS key in an authorized environment.
- Store synthetic test credentials in Secrets Manager.
- Validate authorized and unauthorized secret retrieval.
- Review relevant CloudTrail management events.
- Capture sanitized implementation evidence.
- Review costs and remove temporary lab resources after testing.

## Lab Scope

This project documents an AWS sandbox learning exercise. It does not claim successful production deployment or completed end-to-end encryption and secrets management testing.

## Author

**Getenet Woldu**

Cloud Support | Identity & Access Management | AWS Cloud Security

[Return to AWS Portfolio](../README.md)
