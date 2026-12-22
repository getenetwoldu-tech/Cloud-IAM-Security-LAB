# Access and audit validation

| Scenario | Expected | Actual | Outcome |
| --- | --- | --- | --- |
| Alex assigned to application | Allowed | Toolkit home displayed Alex; Entra Success | Pass |
| Jordan authenticated but unassigned | Denied | AADSTS50105; Entra Failure | Pass |
| Daniel direct assignment | Assignment recorded | Audit targets Daniel and Harbor View app | Verified |
| Daniel SSO | Allowed if all prerequisites are satisfied | Not exercised | Not tested |
| MFA enrollment | Registered method | Security info showed Authenticator for Alex and Jordan | Verified |
| Fresh MFA challenge during final app tests | Not asserted | Previously satisfied first-factor details | Not demonstrated |

## Audit evidence

- December 21, 2026, 10:18:52 PM PST: Add service principal, Success.
- December 22, 2026, 6:59:11 AM PST: two Add app role assignment grant events, Success. The detailed record inspected for Daniel listed the app service principal, Daniel as target, and role display value msiam_access. The initiator was the lab administrator.
- Around 7:12 AM PST: successful service principal updates, credential creation and policy addition events.
- Around 7:39 AM PST: successful service principal update events, consistent with the final SAML configuration save; exact modified attributes for these events were not inspected.

Sign-in logs answer who attempted access and whether it succeeded. The audit logs support investigation of administrative changes. Do not infer an unverified policy type or role claim from a generic audit event.

The accompanying CSVs are manually reconstructed summaries with private identifiers omitted, not raw Microsoft exports.
