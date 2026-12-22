# Evidence index

The 28 included images are sanitized copies of original lab screenshots. The dates/times identify the original screen where known (local Pacific time, December 21–22, 2026).

| # | Screenshot | Original view / time |
| --- | --- | --- |
| 01 | [01-enterprise-application-created.png](../screenshots/01-enterprise-application-created.png) | Enterprise application creation |
| 02 | [02-application-access-properties.png](../screenshots/02-application-access-properties.png) | Application properties |
| 03 | [03-assigned-users.png](../screenshots/03-assigned-users.png) | Users and groups, Alex and Daniel |
| 04 | [04-basic-saml-configuration.png](../screenshots/04-basic-saml-configuration.png) | Initial saved values, 7:12 AM |
| 05 | [05-saml-attributes-and-claims.png](../screenshots/05-saml-attributes-and-claims.png) | Attributes and claims, 7:20 AM |
| 06 | [06-final-saml-configuration.png](../screenshots/06-final-saml-configuration.png) | Final generated toolkit URLs, 7:40 AM |
| 07 | [07-nameid-claim-configuration.png](../screenshots/07-nameid-claim-configuration.png) | NameID, 7:50 AM |
| 08 | [08-mfa-registration-error.png](../screenshots/08-mfa-registration-error.png) | My Sign-ins BadRequest, 8:02 AM |
| 09 | [09-mfa-registration-success.png](../screenshots/09-mfa-registration-success.png) | Alex security info, 8:05 AM |
| 10 | [10-authorized-user-sso-success.png](../screenshots/10-authorized-user-sso-success.png) | Toolkit home as Alex, 8:08 AM |
| 11 | [11-interrupted-sign-in-details.png](../screenshots/11-interrupted-sign-in-details.png) | Alex status Interrupted, 8:12 AM |
| 12 | [12-password-expiration-root-cause.png](../screenshots/12-password-expiration-root-cause.png) | Additional details, 8:12 AM |
| 13 | [13-authentication-details.png](../screenshots/13-authentication-details.png) | Interrupted event details, 8:15 AM |
| 14 | [14-sso-before-and-after-validation.png](../screenshots/14-sso-before-and-after-validation.png) | Alex Success and Interrupted, 8:27 AM |
| 15 | [15-successful-sso-authentication-details.png](../screenshots/15-successful-sso-authentication-details.png) | Previously satisfied, 8:29 AM |
| 16 | [16-jordan-smith-mfa-registration.png](../screenshots/16-jordan-smith-mfa-registration.png) | Jordan security info, 8:36 AM |
| 17 | [17-unauthorized-user-access-denied.png](../screenshots/17-unauthorized-user-access-denied.png) | AADSTS50105, 8:37 AM |
| 18 | [18-sso-access-control-validation.png](../screenshots/18-sso-access-control-validation.png) | Alex and Jordan log results, 8:46 AM |
| 19 | [19-access-denied-root-cause.png](../screenshots/19-access-denied-root-cause.png) | Error 50105 and reason, 8:50 AM |
| 20 | [20-authentication-vs-authorization.png](../screenshots/20-authentication-vs-authorization.png) | Jordan authentication details, 8:50 AM |
| 21 | [21-enterprise-application-audit-logs.png](../screenshots/21-enterprise-application-audit-logs.png) | Creation and assignment events, 8:52:08 AM |
| 22 | [22-saml-configuration-audit-logs.png](../screenshots/22-saml-configuration-audit-logs.png) | Updates, 8:52:12 AM |
| 23 | [23-audit-assignment-initiator.png](../screenshots/23-audit-assignment-initiator.png) | Actor details, 8:53:48 AM |
| 24 | [24-audit-assignment-target.png](../screenshots/24-audit-assignment-target.png) | Daniel and service principal, 8:53:55 AM |
| 25 | [25-audit-assignment-modified-properties.png](../screenshots/25-audit-assignment-modified-properties.png) | Assignment grant fields, 8:53:59 AM |
| 26 | [26-toolkit-trust-configuration.png](../screenshots/26-toolkit-trust-configuration.png) | Toolkit trust configuration and RAW certificate, 7:36 AM |
| 27 | [27-toolkit-generated-endpoints.png](../screenshots/27-toolkit-generated-endpoints.png) | Generated SP and ACS endpoints, 7:37 AM |
| 28 | [28-saml-configuration-initial-state.png](../screenshots/28-saml-configuration-initial-state.png) | Initial SAML configuration fields, 7:01 AM |

The public evidence set excludes duplicate and unrelated views. The original captures remain private.

## Public-release checklist

- [ ] Work on copies, retain originals privately.
- [ ] Remove administrator email, actual tenant domain and real UPN suffixes.
- [ ] Mask tenant, user, object, app, role, service principal, session, token, request, correlation and PUID identifiers; hide configuration-specific SP URL suffixes.
- [ ] Mask IP addresses, device identifiers, personal device details, browser address bar and unrelated tabs/notifications.
- [ ] Never publish passwords, MFA QR codes, raw SAML assertions, session cookies or credential/token material.
- [ ] Keep RAW certificate and metadata XML outside the public repository (the public signing certificate is not a private key, but is unnecessary here).
- [ ] Use opaque redaction, export flattened PNG or WebP copies, reopen and inspect at full size. Check thumbnails and metadata for residual identifiers.
- [ ] Retain fictional employee names, app name, status, error code, generic field labels and times as useful evidence.
