import json
import os
import boto3

from datetime import datetime, timezone
from botocore.exceptions import ClientError, BotoCoreError


# Initialize AWS service clients
ec2 = boto3.client("ec2")
s3 = boto3.client("s3")
iam = boto3.client("iam")


def lambda_handler(event, context):
    try:
        # Collect EC2 inventory in the current region
        states = {}

        paginator = ec2.get_paginator("describe_instances")

        for page in paginator.paginate():
            for reservation in page["Reservations"]:
                for instance in reservation["Instances"]:
                    state = instance["State"]["Name"]
                    states[state] = states.get(state, 0) + 1

        # Collect S3 bucket inventory
        bucket_count = 0

        for page in s3.get_paginator("list_buckets").paginate():
            bucket_count += len(page.get("Buckets", []))

        # Collect IAM account security statistics
        summary = iam.get_account_summary()["SummaryMap"]

        # Build the security and resource report
        report = {
            "report_name": "AWS Security Resource Reporter",
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "ec2_region": os.environ["AWS_REGION"],
            "status": "SUCCESS",
            "ec2": {
                "running_instances": states.get("running", 0),
                "stopped_instances": states.get("stopped", 0),
                "instances_by_state": states
            },
            "s3": {
                "total_buckets": bucket_count
            },
            "iam": {
                "total_users": summary.get("Users"),
                "total_roles": summary.get("Roles"),
                "total_groups": summary.get("Groups"),
                "account_mfa_enabled": summary.get("AccountMFAEnabled")
            }
        }

        # Write structured report to CloudWatch Logs
        print(json.dumps(report))

        return report

    except (ClientError, BotoCoreError) as error:
        error_code = (
            error.response["Error"]["Code"]
            if isinstance(error, ClientError)
            else type(error).__name__
        )

        print(json.dumps({
            "status": "ERROR",
            "error_code": error_code
        }))

        raise RuntimeError(
            f"Security report failed: {error_code}"
        ) from None
