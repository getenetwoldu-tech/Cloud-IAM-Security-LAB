# Architecture and Trust Boundaries

## Components

| Component | Responsibility |
|---|---|
| Microsoft Entra ID | Authenticates the directory identity; issues the signed SAML assertion for the assigned application. |
| Enterprise application | Defines SAML configuration, claims and allowed assignments. |
| AWS IAM SAML provider | Stores the trusted identity provider metadata and verifying certificate. |
| AWS IAM role trust policy | Allows the particular SAML provider to assume the role with the intended audience. |
| AWS STS | Exchanges the accepted SAML assertion for temporary role credentials. |
| AWS permission policy | Authorizes permitted actions in the role session. |
| CloudTrail and Entra logs | Provide evidence of role assumption and sign-in activity. |

## Authentication versus authorization

Authentication starts in Entra ID. The assertion contains the identity, audience and AWS role mapping. AWS validates the assertion against its configured provider and the role trust policy before issuing a session. Authorization is then evaluated by AWS when the session performs an API action; a successful SSO login does not grant unrestricted administrative privileges.

## Boundaries

- Trust metadata and certificates establish the federation relationship; private signing keys remain with the identity provider.
- The role and SAML provider belong to the same AWS account in this lab.
- The global SAML sign-in endpoint was used. CloudTrail federation evidence appeared in `us-east-1`, while EC2 inventory was opened in `us-east-2`.
- The static role mapping is suitable for a tightly assigned single-role lab. At enterprise scale, prefer governed app roles and explicit group-to-role mappings or evaluate IAM Identity Center.
