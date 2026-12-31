# Project 9 — Cloud Security Detection & Incident Response

**Completed offline lab and reproducible detection demonstration** | AWS CloudTrail · Python · IAM · Security Operations

Investigated AWS management-event history from an authorized personal lab, built a privacy-preserving event pipeline, and documented security alert triage and recommended response actions.

## Results

| Metric | Observed AWS lab | Synthetic demo |
|---|---:|---:|
| Input records | 5,878 | 13 |
| Unique events analyzed | 2,939 | 13 |
| Duplicate records excluded | 2,939 | 0 |
| Findings | 32 | 11 |
| Distinct events flagged | 32 | 10 |
| Critical / High / Medium / Low | 0 / 32 / 0 / 0 | 1 / 8 / 2 / 0 |

Observed findings: 14 successful root logins (all used MFA), 15 IAM configuration changes, and 3 security group ingress changes. All 32 involved the root identity. These are rule-based alerts, not confirmed compromises. Authorization remains unverified.

## Reproduce the demonstration

Python 3.10+; no third-party packages, AWS credentials, or cloud connection required.

```bash
python3 scripts/detect_security_events.py --input data/simulated-security-events.json --output reports/simulated-security-findings.csv
python3 -m unittest discover -s tests -v
```

Expected: 11 findings from 13 synthetic events, covering all seven detection rules. The original Mac run passed 16 detection tests; the reconstructed publication package passes 20 tests including four sanitizer tests.

## Project evidence and documentation

- [Architecture](architecture/security-detection-architecture.md)
- [Implementation guide](docs/implementation-guide.md)
- [Incident response playbook](docs/incident-response-playbook.md)
- [Observed security investigation](reports/observed-security-triage.md)
- [Synthetic findings](reports/simulated-security-findings.csv)
- [Synthetic execution transcript](reports/synthetic-run.txt)
- [Test validation transcript](reports/validation-results.txt)
- [Redacted screenshot evidence and index](screenshots/README.md)
- [Detection scripts](scripts/)
- [Automated tests](tests/)
- [Synthetic dataset](data/simulated-security-events.json)

## Skills demonstrated

AWS CloudTrail management-event analysis; privileged access review; root/MFA auditing; Python JSON/CSV automation; duplicate detection; evidence minimization; severity classification; incident triage; unit testing; technical documentation.

## Evidence handling and scope

Original CloudTrail logs and detailed observed findings remain private outside the repository. Only aggregate observations, synthetic data, and cropped or visibly redacted screenshots are published. The source code and documentation in this package were reconstructed from the lab screenshots and command history, with additional input-safety checks and sanitizer tests. The observed results were transcribed from screenshots, not independently rerun against the private exports. The synthetic demonstration was rerun for this package.

This is an offline detection lab, not a deployed SIEM or automated remediation system. No AWS infrastructure was modified by the offline workflow. Detection rules are limited in scope; sanitized records lack exact timestamps and resource details, limiting correlation and authorization verification. Absence of an error field does not prove success.

**Author:** Getenet Woldu — Cloud Support | Identity & Access Management | Cloud Security
**Lab date:** December 30, 2026
