"""Offline rule-based detector for normalized CloudTrail records."""
import argparse
import csv
import json
from pathlib import Path
from collections import Counter

PRIVATE = Path.home() / "Downloads/project-9-private-evidence"
IAM_CHANGES = {
    "CreateUser", "DeleteUser", "AttachRolePolicy", "AttachUserPolicy",
    "AttachGroupPolicy", "DetachRolePolicy", "PutUserPolicy", "PutRolePolicy",
    "CreatePolicy", "CreatePolicyVersion", "AddUserToGroup", "RemoveUserFromGroup"
}
NETWORK_CHANGES = {
    "AuthorizeSecurityGroupIngress", "PutBucketPolicy",
    "PutBucketPublicAccessBlock", "DeleteBucketPublicAccessBlock"
}

def detect(event):
    alerts = []
    name = event["event_name"]
    identity = event["identity_type"]
    mfa = event["mfa_used"]
    outcome = event["outcome"]
    def alert(rule, severity, description):
        alerts.append({
            "record_id": event["record_id"], "rule_id": rule,
            "severity": severity, "event_name": name, "identity_type": identity,
            "mfa_used": mfa, "outcome": outcome, "finding": description
        })
    if name == "ConsoleLogin":
        if identity == "Root" and outcome == "Success":
            alert("IAM-001", "HIGH", "Successful root account login")
        if mfa == "No" and outcome == "Success":
            alert("IAM-002", "HIGH", "Successful login without MFA")
        if outcome == "Failure":
            alert("IAM-003", "MEDIUM", "Failed console login")
    if name in IAM_CHANGES:
        alert("IAM-004", "MEDIUM" if outcome == "ErrorReported" else "HIGH",
              "IAM configuration change or attempt")
    if name == "CreateAccessKey":
        alert("IAM-005", "MEDIUM" if outcome == "ErrorReported" else "HIGH",
              "Access key creation or attempt")
    if name in {"StopLogging", "DeleteTrail"}:
        alert("LOG-001", "CRITICAL" if outcome == "NoErrorReported" else "HIGH",
              "CloudTrail logging change or attempt")
    if name in NETWORK_CHANGES:
        alert("SEC-001", "MEDIUM" if outcome == "ErrorReported" else "HIGH",
              "Network or storage access change or attempt")
    return alerts

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=PRIVATE / "cloudtrail-sanitized.json")
    parser.add_argument("--output", type=Path, default=PRIVATE / "security-findings.csv")
    args = parser.parse_args()
    if args.input.resolve() == args.output.resolve():
        raise SystemExit("Input and output must be different")
    events = json.loads(args.input.read_text())
    if not isinstance(events, list) or not events:
        raise SystemExit("Invalid or empty event dataset")
    ids = [event["record_id"] for event in events]
    if len(set(ids)) != len(ids):
        raise SystemExit("Expected unique normalized record IDs")
    findings = [finding for event in events for finding in detect(event)]
    fields = ["record_id", "rule_id", "severity", "event_name",
              "identity_type", "mfa_used", "outcome", "finding"]
    with args.output.open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(findings)
    args.output.chmod(0o600)
    counts = Counter(item["severity"] for item in findings)
    print("PROJECT 9 - CLOUD SECURITY DETECTION ENGINE")
    print(f"Unique events analyzed: {len(events)}")
    print(f"Security findings: {len(findings)}")
    print(f"Events flagged: {len(set(f['record_id'] for f in findings))}")
    for severity in ["CRITICAL", "HIGH", "MEDIUM", "LOW"]:
        print(f"{severity}: {counts[severity]}")
    print("\nDETECTION RULE SUMMARY")
    for rule, count in sorted(Counter(f["rule_id"] for f in findings).items()):
        print(f"{rule}: {count}")
    print("\nReport:", args.output.name)
    print("Mode: Offline read-only analysis")
    print("AWS resources modified: None")
    print("Detection execution: COMPLETE")

if __name__ == "__main__":
    main()
