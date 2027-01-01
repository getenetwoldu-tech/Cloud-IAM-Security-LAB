# Implementation Guide

## Prerequisites

Use a test AWS account, an Entra tenant and an authorized administrator with the necessary IAM and enterprise-application permissions. Never publish the tenant metadata, secrets or live credentials. Use a separate test account in Entra. This is direct IAM SAML federation, not an IAM Identity Center integration.

## 1. Configure Entra SSO

1. In Microsoft Entra admin center, open Enterprise applications and add the AWS Single-Account Access gallery application.
2. Name it `Project 4 - AWS Entra SAML Federation`.
3. Open Single sign-on, choose SAML, and configure the Identifier and Reply URL to `https://signin.aws.amazon.com/saml`.
4. Confirm that the signing certificate is active. Obtain the app-specific federation metadata XML privately; keep it outside the repository.

## 2. Create AWS trust and role

1. In AWS IAM, open Identity providers, choose Add provider, choose SAML, and name it `EntraID-Project4-SAML`.
2. Upload the Entra federation metadata XML to establish trust.
3. In IAM Roles, choose Create role, select SAML 2.0 federation and choose the provider.
4. Configure the audience condition key `SAML:aud`, operator `StringEquals`, value `https://signin.aws.amazon.com/saml`. Check for stray whitespace before saving.
5. Attach the AWS managed policy `AmazonEC2ReadOnlyAccess`. Name the role `Project4-Entra-EC2-ReadOnly`.
6. Review the trusted principal, action and audience; create the role. Compare to the [sanitized template](../policies/saml-role-trust-policy.json).

## 3. Assign the user and map claims

1. Open the enterprise application's Properties. Enable sign-in, require assignment, and make the app visible to assigned users.
2. Under Users and groups, assign only the designated test identity.
3. Under Single sign-on > Attributes & Claims, edit the Role claim to the role/provider ARN pair. Keep the RoleSessionName mapped to UPN and session duration at 900 seconds.
4. Save changes. See [claim mapping](saml-claim-mapping.md).

## 4. Validate SSO and permissions

1. Open a separate incognito browser and navigate to Microsoft My Apps.
2. Sign in as the assigned test identity and launch the AWS app. Confirm the assumed role and EC2 inventory access; do not launch an instance.
3. Back in the administrative AWS session, use IAM Policy Simulator against the new IAM role to evaluate DescribeInstances, DescribeSecurityGroups, RunInstances, StopInstances and TerminateInstances.
4. Expand RunInstances to see its resource-level evaluations.
5. Check the CloudTrail event history for `AssumeRoleWithSAML` and the Entra app sign-in logs for corresponding successful entries. Compare timestamps in UTC.

## Troubleshooting notes

| Symptom | Check |
|---|---|
| Role trust validation fails | Choose SAML 2.0 federation instead of AWS service; select correct provider and inspect exact audience. |
| AWS cannot match a Role claim | Confirm both full ARNs, comma separator, account and role/provider names. |
| User cannot access My Apps application | Confirm sign-in enabled and assignment to the application. |
| Access denied in AWS service widgets | Distinguish successful federation from restricted permissions; do not broaden privileges merely to remove unrelated widget errors. |
| No EC2 instances appear | Check the intended region and permission result; an empty accessible inventory does not mean the API was denied. |
| Missing CloudTrail events | Check region, event-name filter and time range; correlate with Entra UTC sign-in timestamps. |

## Cleanup

If the lab is no longer needed, sign out of the federated session, remove the test user's enterprise-app assignment, and remove the project-specific role and SAML identity provider after confirming no other dependencies. Remove the enterprise app if it is no longer used. Do not delete unrelated roles or services. Cleanup and account-wide billing were not independently verified.
