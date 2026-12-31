# Security detection architecture

```mermaid
flowchart TD
    A[AWS CloudTrail Event History] --> B[Manual JSON exports - private]
    B --> C[Validate structure and deduplicate by event ID]
    C --> D[Allowlist and normalize private records]
    D --> E[Offline Python detection engine]
    F[Synthetic test dataset] --> E
    E --> G[Private detailed findings]
    E --> H[Synthetic CSV and unit tests]
    G --> I[Manual preliminary triage]
    I --> J[Aggregate observed report]
    H --> K[GitHub publication package]
    J --> K
    I --> L[Authorization verification and response recommendations]
```

## Trust boundaries

- AWS console: authorized manual viewing and exporting only.
- Private local folder: raw logs, normalized actual records and detailed findings.
- Public repository: source code, synthetic fixtures/results, aggregate observations, and edited evidence.
- No cloud deployment or network connection is required for the local detection workflow.

The pipeline discards duplicate event IDs, stops on conflicting duplicates, and exports only a locally assigned record number, allowlisted event name, identity type, MFA status and outcome. Identifying values and raw event content remain private.
