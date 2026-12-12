# AWS KMS & Secrets Manager Security Lab

**Status: Sandbox restricted — partially completed**

## Project Objective

Explore AWS encryption, secrets management, and
IAM permission enforcement in a restricted
AWS training environment.

## AWS Services

- AWS Key Management Service (KMS)
- AWS Secrets Manager
- AWS Identity and Access Management (IAM)

## Implementation and Findings

### 1. KMS Key Configuration

Attempted to create a symmetric customer-managed
KMS key.

The request returned an AccessDeniedException
because no identity-based policy allowed the
kms:CreateKey action.

Key creation was not completed.

#### Implementation Evidence

![Redacted AWS KMS AccessDeniedException](./kms-review-keys.png)

*Figure 1: AWS KMS key creation denied because the sandbox IAM identity lacked the required `kms:CreateKey` permission. AWS account and identity information have been redacted.*


### 2. Secrets Manager

Explored key-value secret configuration and
selected the default AWS-managed encryption key.

Successful secret creation and retrieval have
not yet been verified.

## Security Lessons Learned

- Apply the principle of least privilege.
- Avoid hardcoding passwords in source code.
- Never publish credentials in screenshots.
- Respect sandbox permission restrictions.
- Investigate AccessDenied errors before
  requesting additional permissions.

## Next Steps

- Create a customer-managed KMS key in an
  authorized environment.
- Store synthetic credentials in Secrets Manager.
- Validate authorized and unauthorized access.
- Review relevant CloudTrail events.
- Capture sanitized implementation evidence.
- Remove lab resources after testing.
