"""Normalize authorized CloudTrail exports to a minimal, private schema."""
import argparse
import json
from pathlib import Path

PRIVATE = Path.home() / "Downloads/project-9-private-evidence"
ALLOWED_EVENTS = {
    "ConsoleLogin", "CreateUser", "DeleteUser", "CreateAccessKey",
    "DeleteAccessKey", "AttachUserPolicy", "AttachRolePolicy",
    "AttachGroupPolicy", "DetachRolePolicy", "PutUserPolicy",
    "PutRolePolicy", "CreatePolicy", "CreatePolicyVersion",
    "AddUserToGroup", "RemoveUserFromGroup", "StopLogging", "DeleteTrail",
    "UpdateTrail", "AuthorizeSecurityGroupIngress", "PutBucketPolicy",
    "PutBucketPublicAccessBlock", "DeleteBucketPublicAccessBlock",
    "DeactivateMFADevice"
}
IDENTITY_TYPES = {
    "Root", "IAMUser", "AssumedRole", "AWSService", "FederatedUser",
    "IdentityCenterUser", "AWSAccount"
}

def sanitize(files):
    seen = {}
    sanitized = []
    total = duplicates = conflicts = 0
    for file in files:
        data = json.loads(file.read_text())
        records = data if isinstance(data, list) else (
            data.get("Records", data.get("Events")) if isinstance(data, dict) else None
        )
        if not isinstance(records, list):
            raise ValueError("Unsupported export format")
        for record in records:
            total += 1
            event = record.get("CloudTrailEvent", record)
            if isinstance(event, str):
                event = json.loads(event)
            event_id = event.get("eventID") or record.get("EventId")
            if not event_id:
                raise ValueError("Missing event ID")
            if event_id in seen:
                duplicates += 1
                if seen[event_id] != event:
                    conflicts += 1
                continue
            seen[event_id] = event
            identity = event.get("userIdentity") or {}
            additional = event.get("additionalEventData") or {}
            response = event.get("responseElements") or {}
            name = event.get("eventName", "Unknown")
            actor = identity.get("type", "Unknown")
            mfa = additional.get("MFAUsed")
            if mfa is None:
                session = identity.get("sessionContext") or {}
                mfa = (session.get("attributes") or {}).get("mfaAuthenticated")
            mfa = str(mfa).lower()
            mfa_status = "Yes" if mfa in ("yes", "true") else (
                "No" if mfa in ("no", "false") else "Unknown")
            if name == "ConsoleLogin":
                login = response.get("ConsoleLogin")
                outcome = login if login in ("Success", "Failure") else "Unknown"
            elif event.get("errorCode"):
                outcome = "ErrorReported"
            else:
                outcome = "NoErrorReported"
            sanitized.append({
                "record_id": len(sanitized) + 1,
                "event_name": name if name in ALLOWED_EVENTS else "Other",
                "identity_type": actor if actor in IDENTITY_TYPES else "Unknown",
                "mfa_used": mfa_status, "outcome": outcome
            })
    if conflicts:
        raise ValueError(f"STOP: {conflicts} conflicting duplicate records. Review required.")
    if not sanitized:
        raise ValueError("No events available")
    return sanitized, total, duplicates

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", type=Path, default=PRIVATE)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    output = args.output or args.input_dir / "cloudtrail-sanitized.json"
    files = sorted(args.input_dir.glob("cloudtrail-events-*.json"))
    if output.resolve() in {f.resolve() for f in files}:
        raise SystemExit("Output must not overwrite original evidence")
    try:
        sanitized, total, duplicates = sanitize(files)
    except (ValueError, TypeError, AttributeError, OSError) as exc:
        # Avoid printing arbitrary raw input.
        raise SystemExit("Sanitization failed; review input privately.") from None
    output.write_text(json.dumps(sanitized, indent=2))
    output.chmod(0o600)
    print("CLOUDTRAIL SANITIZATION SUMMARY")
    print(f"Total records processed: {total}")
    print(f"Duplicate records excluded: {duplicates}")
    print("Conflicting duplicates: 0")
    print(f"Sanitized unique records: {len(sanitized)}")
    print("Original evidence preserved: Yes")
    print("AWS resources modified: None")
    print("Sanitization: COMPLETE")

if __name__ == "__main__":
    main()
