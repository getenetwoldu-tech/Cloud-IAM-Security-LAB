# IAM audit architecture

```mermaid
flowchart LR
  A[Authorized lab administrator] --> B[Delegated Graph session]
  B --> C[Read-only inventory]
  C --> D[Access audit function]
  P[Department and app policy] --> D
  T[Offline synthetic test data] --> D
  D --> E[PASS or REVIEW]
  E --> F[Structured results and report export]
  F --> G[Manual administrator review]
```

## Components

| Component | Responsibility |
|---|---|
| Microsoft Entra ID | Lab identity and enterprise app directory |
| Microsoft Graph PowerShell | Read-only user, group, membership and assignment collection |
| Audit runner | Validate tenant, scopes, directory assumptions and app configuration |
| Audit function | Compare normalized direct memberships and direct user assignments to policy |
| Offline tests | Exercise audit logic without changing the directory |
| Reports | Reconstructed example exports for portfolio review |
| Administrator | Validate findings and decide on remediation |

Data and credentials stay in the authorized session. Publish only sanitized example outputs. The live baseline and offline examples remain separate. This is a lab design, not a production security assurance system.
