# Implementation guide

## Original lab workflow

1. Check Python, Git and VS Code. Create a virtual environment. Boto3 was installed during setup, but the offline scripts use only Python's standard library.
2. Check AWS billing and credits before working. Review CloudTrail Event History in the authorized personal lab; export JSON manually.
3. Store originals in a separate private directory with restricted permissions. Do not copy them into GitHub.
4. Validate JSON and event identifiers, detect duplicates, and normalize a minimal schema.
5. Run the detector and review aggregate findings by rule, severity, identity and outcome.
6. Document preliminary triage, authorization gaps and recommended actions.
7. Run tests using synthetic data and review publication files for sensitive values.

## Local reproduction

From the project root:

```bash
python3 scripts/detect_security_events.py --input data/simulated-security-events.json --output reports/simulated-security-findings.csv
python3 -m unittest discover -s tests -v
```

For authorized private logs only, keep all files and outputs outside the repository:

```bash
mkdir -p ~/Downloads/project-9-private-evidence
chmod 700 ~/Downloads/project-9-private-evidence
python3 scripts/sanitize_cloudtrail.py
python3 scripts/detect_security_events.py
```

Place original JSON files named `cloudtrail-events-01.json`, etc., into that private directory before sanitizing. The sanitizer accepts a JSON array or a Records/Events wrapper, including nested CloudTrailEvent strings. It writes `cloudtrail-sanitized.json`; the detector writes `security-findings.csv` in the private folder by default. The scripts do not modify AWS or request credentials. Use the CLI help for custom paths. Do not publish these private outputs.

## Validation

The original lab screenshots report 16 successful detection tests and a publication-copy scan with no potential sensitive matches across 11 files. This reconstructed package additionally tests sanitizer allowlisting, duplicate handling and conflicting or missing event IDs; see the included actual 20-test transcript.

Before publishing, manually review every file (especially screenshots). Automated pattern scanning cannot prove absence of secrets.
