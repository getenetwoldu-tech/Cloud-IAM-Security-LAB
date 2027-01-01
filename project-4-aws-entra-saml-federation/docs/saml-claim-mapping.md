# SAML Claims

The following is a sanitized transcription of the configuration used in the lab, not a captured SAML assertion.

| Claim | Source/value |
|---|---|
| Unique User Identifier (Name ID) | user.userprincipalname |
| https://aws.amazon.com/SAML/Attributes/Role | Static comma-delimited ARN pair below |
| https://aws.amazon.com/SAML/Attributes/RoleSessionName | user.userprincipalname |
| https://aws.amazon.com/SAML/Attributes/SessionDuration | Constant string "900" |

Role claim constant (enter as a single string; substitute the AWS account ID on both sides, without angle brackets):

```text
arn:aws:iam::<AWS_ACCOUNT_ID>:role/Project4-Entra-EC2-ReadOnly,arn:aws:iam::<AWS_ACCOUNT_ID>:saml-provider/EntraID-Project4-SAML
```

The initial gallery default `user.assignedroles` was changed to the static value for this lab. The Name ID and role session name were sourced from the user's UPN; actual UPNs are intentionally withheld. The namespace is `https://aws.amazon.com/SAML/Attributes` for the AWS claims.

The [trust policy template](../policies/saml-role-trust-policy.json) records the reviewed policy including both the exact audience condition and the console-generated wildcard condition. Both must match. The exact global endpoint constraint is the tighter one. The placeholder makes the JSON safe to share but it must be replaced before use. AWS permissions were assigned separately with the managed policy `arn:aws:iam::aws:policy/AmazonEC2ReadOnlyAccess`.
