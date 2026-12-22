# SAML trust and access flow

```mermaid
sequenceDiagram
    actor User as Employee
    participant SP as SAML Toolkit (SP)
    participant IdP as Microsoft Entra ID (IdP)
    participant Logs as Entra sign-in logs
    User->>SP: Start SP-initiated login
    SP-->>User: Redirect with SAML request
    User->>IdP: Authenticate or reuse session
    IdP->>IdP: Check application assignment
    alt Assigned user
        IdP-->>User: Signed SAML response
        User->>SP: Submit response to ACS
        SP->>SP: Validate response and match identity
        SP-->>User: Application session
        IdP->>Logs: Success
    else Unassigned user
        IdP-->>User: AADSTS50105 access denied
        IdP->>Logs: Failure
    end
```

Conceptual protocol diagram. Entra is the identity provider and the toolkit is the service provider. The Entity ID identifies the SP, the ACS receives SAML responses, and the exported public signing certificate supports verification of signatures. NameID maps the asserted identity to the existing toolkit account. Exact assertions, validation internals and network traffic were not inspected.
