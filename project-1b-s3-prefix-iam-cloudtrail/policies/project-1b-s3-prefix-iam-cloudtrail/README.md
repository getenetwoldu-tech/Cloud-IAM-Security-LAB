# Project 1B: Least-Privilege S3 Prefix Access & CloudTrail Audit Lab

## Architecture & Flow
<!-- Add your own architecture diagram image here later -->

## What Was Built & Tested
* **IAM Policy (`LabTeamAS3ReadWritePolicy`):** Scoped `s3:ListBucket` with `s3:prefix` conditions (`team-a/*`, `team-a/`) and restricted `s3:GetObject` and `s3:PutObject` to `arn:aws:s3:::YOUR-BUCKET-NAME/team-a/*`.
* **IAM Role (`LabTeamAS3Role`):** Attached the customer-managed least-privilege policy to the role and evaluated access behavior.
* **IAM Policy Simulator Validation:** Verified allowed access for `GetObject` and `PutObject` on the permitted prefix, and implicit denials where no matching allow statement applied (such as `DeleteObject` or non-matching prefixes).
* **CloudTrail & STS Audit:** Checked `us-east-1` CloudTrail Event History for IAM creation/attachment events (`CreatePolicy`, `CreateRole`, `AttachRolePolicy`) and observed `AccessDenied` when `sts:AssumeRole` was attempted from a root account session.
* **Cleanup:** Deleted test S3 objects/bucket, `LabTeamAS3Role`, and `LabTeamAS3ReadWritePolicy` after testing.
## Step-by-Step Lab Log & Fixes
* **Policy Setup (JSON Editor):** Started from the default IAM JSON editor, then added prefix-scoped `s3:ListBucket` (`team-a/*`, `team-a/`) and `s3:GetObject` / `s3:PutObject` (`.../team-a/*`) statements.
* **Policy Creation Validation:** Caught `Failed to create policy. Policy name is required.` on the review screen when the name field was blank, then entered `LabTeamAS3ReadWritePolicy` and created the policy.
* **Role & Policy Simulator Testing:** Attached `LabTeamAS3ReadWritePolicy` to `LabTeamAS3Role`, loaded both in the IAM Policy Simulator, and queued `GetObject`, `PutObject`, and `DeleteObject` to verify least-privilege boundaries.
* **S3 Upload & Cleanup:** Uploaded `test.txt.docx` to verify bucket access, then cleaned up test objects/bucket and IAM resources after testing.

