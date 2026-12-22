# Project 7 — Microsoft Entra Enterprise SSO & Authentication Management

**Harbor View Technologies | Hands-on IAM lab | December 21–22, 2026**

## Executive summary

Configured a SAML 2.0 enterprise application in Microsoft Entra ID using the Microsoft Entra SAML Toolkit as a sample service provider. The objective was to restrict access to designated employees, validate a successful federated sign-in, diagnose authentication interruptions and demonstrate that an authenticated but unassigned user cannot access the application.

This is a personal lab using fictional employee identities from [Project 6](../project-6-azure-identity-lifecycle-management/README.md), not a production deployment.

## Results

| Control or test | Observed outcome |
| --- | --- |
| Enterprise application | Harbor View - Enterprise SSO created and configured |
| Application access | Assignment required; Alex Carter and Daniel Miller directly assigned |
| SAML integration | Entity ID, generated ACS and sign-on URLs configured; NameID uses UPN in email-address format |
| Certificate | Active Entra signing certificate exported as RAW and supplied to toolkit |
| Authentication setup | Microsoft Authenticator registered for Alex and Jordan |
| Positive test | Alex reached application home page and Entra logged Success |
| Negative test | Jordan was denied with AADSTS50105; Entra logged Failure |
| Troubleshooting | Alex's earlier interrupted event identified an expired password; subsequent successful sign-in verified |
| Audit | Application creation/updates, credentials, policy and assignment grant events reviewed; Daniel's grant details inspected |

Daniel's direct assignment was verified, but his end-to-end SSO was not tested. MFA registration was verified, but the final sign-ins show a previously satisfied first-factor requirement rather than evidence of a fresh MFA prompt.

## Architecture

```mermaid
flowchart TD
    U[Employee browser] --> SP[Microsoft Entra SAML Toolkit - service provider]
    SP -->|SAML authentication request| IDP[Microsoft Entra ID - identity provider]
    IDP --> AUTH[Authenticate or reuse valid session]
    AUTH --> CHECK{Application assignment?}
    CHECK -->|Assigned: Alex| SIGN[Issue signed SAML response]
    SIGN -->|Browser posts response| ACS[Toolkit assertion consumer service]
    ACS --> APP[Application session established]
    CHECK -->|Unassigned: Jordan| DENY[Deny access - AADSTS50105]
    IDP -.-> LOG[Entra sign-in logs]
    ADMIN[Lab administrator] -->|Application configuration and assignments| IDP
    ADMIN -.-> AUDIT[Entra audit logs]
```

The diagram describes the conceptual SP-initiated flow, not a captured network trace. See [architecture notes](architecture/saml-flow.md).

## Technology and security controls

- Microsoft Entra ID, enterprise applications and service principals
- SAML 2.0 federation, Entity ID, ACS URL, NameID and X.509 token-signing certificate
- Microsoft Authenticator enrollment and Security Defaults
- Direct application assignment and least-privilege access
- Interactive sign-in logs and directory audit logs

The lab used the existing Entra Free environment and a sample service provider. No new paid Azure resources or premium features were introduced as part of this implementation. Conditional Access policies, group-based assignments and automated provisioning were outside scope.

## Validation timeline (UTC)

| Timestamp | Identity | Status | Interpretation |
| --- | --- | --- | --- |
| 2026-12-22 15:53:06 | Alex Carter | Interrupted | Password expired, as recorded in additional details |
| 2026-12-22 15:58:50 | Alex Carter | Interrupted | Additional interruption; root cause not confirmed |
| 2026-12-22 16:07:51 | Alex Carter | Success | Authorized SSO and previously satisfied first factor |
| 2026-12-22 16:37:26 | Jordan Smith | Failure | Access denied by assignment requirement (50105) |

The first and third records are 14 minutes 45 seconds apart. This is elapsed time between events, not a measured incident resolution SLA.

## Documentation

- [Implementation guide](docs/implementation-guide.md)
- [Troubleshooting report](docs/troubleshooting.md)
- [Access validation and audit results](docs/access-validation.md)
- [Evidence index and redaction checklist](docs/evidence-index.md)
- [Sign-in evidence summary (CSV)](reports/sign-in-validation.csv)
- [Assignment matrix (CSV)](reports/access-matrix.csv)
- [GitHub upload guide](docs/github-upload.md)

## Selected screenshot evidence

- [Final SAML configuration](screenshots/06-final-saml-configuration.png)
- [NameID mapping](screenshots/07-nameid-claim-configuration.png)
- [Alex signed in to the toolkit](screenshots/10-authorized-user-sso-success.png)
- [Expired password troubleshooting](screenshots/12-password-expiration-root-cause.png)
- [Unassigned user blocked (AADSTS50105)](screenshots/17-unauthorized-user-access-denied.png)
- [Combined sign-in results](screenshots/18-sso-access-control-validation.png)
- [Enterprise application audit activity](screenshots/21-enterprise-application-audit-logs.png)

## Evidence and limitations

The documented observations were reconstructed from the lab screenshots, not exported via an API. The raw screenshots, tenant-specific URLs, certificates, metadata and authentication artifacts are intentionally excluded from this package. The [screenshots directory](screenshots/README.md) contains 28 sanitized, flattened copies of the original evidence. Identifying values are masked and unrelated browser chrome is cropped. No synthetic screenshots are presented as actual evidence.

This lab did not inspect raw SAML assertions, test Daniel's login, enforce a custom MFA policy, test certificate rollover or validate full single logout. It does not establish production readiness.

## References

- [Microsoft Entra SAML Toolkit integration](https://learn.microsoft.com/en-us/azure/active-directory/saas-apps/saml-toolkit-tutorial)
- [SAML single sign-on configuration](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/add-application-portal-setup-sso)
- [Troubleshoot error AADSTS50105](https://learn.microsoft.com/en-us/troubleshoot/entra/entra-id/app-integration/error-code-AADSTS50105-user-not-assigned-role)
- [MFA sign-in event details](https://learn.microsoft.com/en-us/azure/active-directory/authentication/howto-mfa-reporting)
