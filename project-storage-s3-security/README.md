
# AWS S3 Security & Data Protection Lab

**Supporting AWS Lab | Cloud Security | IAM | Data Protection**

**Status:** Partially implemented in an AWS sandbox environment.

## Project Overview

This lab demonstrates the configuration of Amazon S3 security controls to reduce unintended public access, protect stored data, enforce secure transport, and support recovery from accidental object changes.

## Technologies Used

- Amazon S3
- AWS IAM
- JSON bucket policies
- Server-side encryption (SSE-S3)
- S3 Object Ownership
- AWS Management Console

## Security Controls Implemented

| Security Control | Implementation |
|---|---|
| Block Public Access | Enabled all four public access block settings |
| Object Ownership | Bucket Owner Enforced with ACLs disabled |
| Versioning | Enabled object versioning to support recovery |
| Encryption at Rest | Configured server-side encryption with S3-managed keys (SSE-S3) |
| Encryption in Transit | Configured a bucket policy to deny insecure HTTP requests |

## Implementation Steps

1. Created a general-purpose Amazon S3 bucket in the us-west-2 region.
2. Configured Bucket Owner Enforced object ownership.
3. Enabled all four S3 Block Public Access settings.
4. Enabled bucket versioning.
5. Configured default SSE-S3 encryption.
6. Created a custom JSON bucket policy to deny requests using insecure transport.

## HTTPS Enforcement Bucket Policy

The following policy represents the lab configuration, with the original bucket name replaced by an example identifier.

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "EnforceHTTPSConnections",
            "Effect": "Deny",
            "Principal": "*",
            "Action": "s3:*",
            "Resource": [
                "arn:aws:s3:::example-security-lab-bucket",
                "arn:aws:s3:::example-security-lab-bucket/*"
            ],
            "Condition": {
                "Bool": {
                    "aws:SecureTransport": "false"
                }
            }
        }
    ]
}
```

The policy uses an explicit Deny statement for requests where secure transport is false. It does not independently grant access to the bucket.

The example bucket name is a placeholder and must be replaced for any future deployment.

## Implementation Evidence

- [S3 bucket policy evidence](./bucket-policy.png)
- [Additional implementation images](./images/)

## Validation and Limitations

The lab documents the configuration of S3 security settings and the custom bucket policy.

Full end-to-end authorization testing, object recovery testing, and independent security auditing were not documented as completed.

This project was implemented in a learning environment and does not represent a production security certification or guarantee.

## Skills Demonstrated

- S3 storage security configuration
- IAM resource-based policies
- JSON policy development
- Explicit deny and conditional access
- Encryption at rest and in transit
- Public access prevention
- Cloud security documentation

## Future Improvements

- Test authorized and unauthorized S3 access.
- Validate HTTP denial and authorized HTTPS access.
- Test object version recovery.
- Evaluate SSE-KMS encryption.
- Review resource cleanup and cost management.

## Author

**Getenet Woldu**

Cloud Support | Identity & Access Management | AWS Cloud Security

[Return to AWS Portfolio](../README.md)
