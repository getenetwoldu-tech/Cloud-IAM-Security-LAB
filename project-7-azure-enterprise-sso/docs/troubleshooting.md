# Authentication troubleshooting report

## Incident A — Interrupted authorized sign-in

**Symptom:** Alex Carter could not initially complete SSO. Microsoft Entra sign-in at 15:53:06 UTC on December 22 showed Interrupted. The record identified an expired password and the authentication details showed a successful password check, with a subsequent unsuccessful unspecified step.

**Investigation:** Reviewed application sign-in logs, confirmed the user/application, examined additional details and authentication results. A separate account security registration page showed BadRequest; its precise cause was not established. A later interrupted record at 15:58:50 UTC was visible but not independently diagnosed.

**Remediation:** Completed the required password update and account security setup, confirmed Microsoft Authenticator registration from the security info page, then retried the application sign-in.

**Validation:** At 16:07:51 UTC, Entra recorded Success and the application displayed Alex's identity. Authentication details showed a previously satisfied first factor. No fresh MFA challenge is claimed.

**Lesson:** Confirm whether interruption arises from account state, authentication requirements or app configuration before changing SAML settings.

## Incident B — Certificate opened by the wrong local application

**Symptom:** Double-clicking the downloaded certificate opened macOS Keychain Access and produced error -25294. Opening the metadata XML in Word also did not help the integration.

**Resolution:** Closed those applications. Selected the original downloaded RAW certificate directly with the toolkit file-upload control; toolkit configuration was created. Certificate import into the Mac's trust store was unnecessary for this integration. The exact reason for the Keychain import failure was not determined.

## Test C — Expected authorization denial

**Symptom:** Jordan Smith had a valid account and registered authentication methods, but the toolkit sign-in returned AADSTS50105.

**Evidence:** Interactive sign-in at 16:37:26 UTC showed Failure, error code 50105, and a missing assignment reason. Authentication details reported a previously satisfied first factor with Succeeded = Yes. The recorded authentication requirement was single-factor.

**Disposition:** Expected security-control behavior, not an incident requiring remediation. Retained the assignment rule and left Jordan unassigned.

**Lesson:** Authentication verifies the identity; authorization determines application access. Do not grant access merely to suppress an expected denial.
