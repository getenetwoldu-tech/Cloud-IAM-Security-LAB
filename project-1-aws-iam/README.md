# Project 1: AWS IAM RBAC, Policy Auditing & Access Guardrails

This folder documents hands-on AWS Identity and Access Management (IAM) work combining foundational Role-Based Access Control (RBAC) with read-only role auditing, Attribute-Based Access Control (ABAC) policy design, Joiner–Mover–Leaver (JML) offboarding guardrails, and IAM Policy Simulator verification.

- **Prior RBAC Lab Notes:** [project-1-aws-iam.md](./project-1-aws-iam.md) (`Network-Engineers` group, `AmazonVPCFullAccess`, and `network-admin-test` privilege boundary testing)

---

## Architecture & Evaluation Flow

```mermaid
flowchart LR
    Analyst[IAM Analyst / Lab Session] --> Audit[IAM Read-Only Audit<br/>GetRole / ListAttachedRolePolicies]
    Audit --> LabRole[(LabRole<br/>arn:aws:iam::470555280140:role/LabRole)]
    Analyst --> Sim[IAM Policy Simulator<br/>SimulateCustomPolicy]
    Sim --> AllowDev[Allow EC2 Start/Stop<br/>Condition: Env=Development]
    Sim --> DenyProd[Implicit/Explicit Deny<br/>Env=Production or Leaver Quarantine]
    Analyst --> Repo[(GitHub Repository<br/>JSON Policies + Sim Evidence)]
```

---

## Sandbox Audit & Guardrails (Account `4705-5528-0140`)

- **Sandbox IAM Guardrail:** Read-only IAM permissions (`iam:CreatePolicy` and creating new IAM users, groups, or roles are restricted; pre-existing `LabRole` and `LabInstanceProfile` are used for lab workloads).
- **Audited Role ARN:** `arn:aws:iam::470555280140:role/LabRole`
- **CloudShell Guardrail:** Sandbox CloudShell environment creation (`cloudshell:CreateEnvironment`) is restricted, so policy authoring, simulation testing, and repository documentation are performed via the AWS Console and local workstation tooling.
- **Why This Matters:** Operating inside a tightly governed account reflects real-world IAM and cloud security workflows where analysts audit existing roles, enforce least privilege and tag-based guardrails, and validate permission logic safely.

---

## Planned Policy & Simulation Artifacts

- `policies/jml_app_developer_abac.json` — Allows `ec2:DescribeInstances` and `ec2:DescribeTags`, while scoping `ec2:StartInstances` and `ec2:StopInstances` to resources tagged `Env=Development`.
- `policies/jml_security_boundary.json` — Defines a maximum permission ceiling for allowed workload and read actions.
- `policies/jml_leaver_quarantine.json` — Models an explicit `Deny` across `"Action": "*"` and `"Resource": "*"` to verify that an explicit deny overrides an allow during offboarding.
- `evidence/` — Stores IAM Policy Simulator screenshots and architecture visuals.

---

## IAM Analyst Interview Takeaways

- **Why test in IAM Policy Simulator when IAM creation is restricted?** It lets you validate ABAC tag conditions (`Env=Development` vs. `Env=Production`) and explicit-deny offboarding rules without creating unauthorized identities or altering restricted IAM resources.
- **How does IAM resolve conflicting permissions?** An explicit `Deny` always overrides any `Allow`; if no statement explicitly allows an action, AWS evaluates it as an `ImplicitDeny`.
