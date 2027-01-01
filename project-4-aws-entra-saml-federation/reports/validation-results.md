# Validation and Audit Report

**Lab date:** 2026-12-31 (Pacific time)

## Federation and permissions

| Test | Outcome | Evidence |
|---|---|---|
| Entra enterprise application assigned to one lab identity | Configured | 14 |
| Federated sign-in from separate browser | Successful | 17, 19, 28 |
| EC2 inventory viewed in Ohio | Successful, empty inventory | 18, 19 |
| DescribeInstances | Allowed in simulator | 21, 22 |
| DescribeSecurityGroups | Allowed in simulator | 21, 22 |
| RunInstances | Implicit deny for image, subnet, instance, network-interface and security-group | 22, 23 |
| StopInstances | Implicit deny | 22 |
| TerminateInstances | Implicit deny | 22 |
| AWS Health and billing | Restricted widgets during live federated session | 17, 18 |

The simulator's implicit denies arise from no matching allow statement for the tested write actions; they are not explicit deny statements. Results are not exhaustive tests of all EC2 APIs or all organization/session conditions. No actual mutating API call was attempted.

## CloudTrail audit trail

Observed management event names during setup and testing:

- `CreateSAMLProvider`
- `CreateRole`
- `AttachRolePolicy`
- `ConsoleLogin` (two test-user sign-ins)
- `AssumeRoleWithSAML` (two matching STS events)

| UTC sign-in / STS event | Entra status | STS error shown | Credential expiration (UTC) | Observed lifetime |
|---|---|---|---|---:|
| 2026-12-31 20:35:38 | Success | None | 2026-12-31 20:50:38 | 15 minutes |
| 2027-01-01 06:16:31 | Success | None | 2027-01-01 06:31:31 | 15 minutes |

The original STS event detail showed a `SAMLUser` identity, the role and SAML-provider ARNs, the global AWS SAML audience, and returned credential expiration. The request's `durationSeconds` field displayed 3600, while expiration minus event time was 900 seconds in both observations, consistent with the configured 15-minute session claim. This is the observed result, not a general guarantee for every SAML session.

The timestamp crossing midnight in UTC represents the evening of December 31 in Pacific time. CloudTrail event history demonstrates the setup and role assumptions; Entra's sign-in records show matching successful application authentications.

## Evidence handling and limitations

Screenshots were sanitized from the original lab artifacts. Selected CloudTrail event summary panels are included; full STS response JSON is intentionally excluded because it contains temporary credential material and other identifying fields. No assertion, federation metadata XML or raw event exports are included. The timestamps and non-sensitive facts above are summarized from the supplied screenshots, not independently queried from either service.

No unassigned-user negative login, MFA enforcement, live write test, policy boundary test, or cleanup verification is claimed.
