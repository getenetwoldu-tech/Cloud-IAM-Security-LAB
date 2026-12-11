# Project 1B: Least-Privilege S3 Prefix Access & CloudTrail Audit Lab

## Architecture & Flow
<!-- Add your own architecture diagram image or Mermaid chart here later -->

## What Was Built & Tested
* **IAM Policy (`LabTeamAS3ReadWritePolicy`):** Scoped `s3:ListBucket` with `s3:prefix` conditions (`team-a/*`, `team-a/`) and restricted `s3:GetObject` and `s3:PutObject` to `arn:aws:s3:::YOUR-BUCKET-NAME/team-a/*`.
* **IAM Role (`LabTeamAS3Role`):** Attached the customer-managed least-privilege policy to the role and evaluated access behavior.
* **IAM Policy Simulator Validation:** Verified allowed access for `GetObject` and `PutObject` on the permitted prefix, and implicit denials where no matching allow statement applied (such as `DeleteObject` or non-matching prefixes).
* **CloudTrail & STS Audit:** Checked `us-east-1` CloudTrail Event History for IAM creation/attachment events (`CreatePolicy`, `CreateRole`, `AttachRolePolicy`) and observed `AccessDenied` when `sts:AssumeRole` was attempted from a root account session.
* **Zero-Spend Cleanup:** Deleted test S3 objects/bucket, `LabTeamAS3Role`, and `LabTeamAS3ReadWritePolicy` after testing.

## Evidence Breakdown (Images 1–10)
* **Image 1 (`evidence/Screenshot_1.jpg`) — IAM Policy JSON Starter View:** Opened the IAM **Create policy** wizard and switched to the **JSON** editor displaying the default `Statement1` template (`2012-10-17`) with the service selector open on the right (`S3` visible). Replaced this starter template with prefix-scoped S3 statements (`Image 3`).
* **Image 2 (`evidence/Screenshot_2.jpg`) — S3 Bucket Verification (`us-west-2`):** Checked the **Amazon S3 -> Buckets** console in `us-west-2` to verify `iam-lab-project1-yourinitials-1210` existed. Replaced real/lab bucket identifiers with a `YOUR-BUCKET-NAME` placeholder in committed policy code and ensured no personal email address remained visible in the header.
* **Image 3 (`evidence/Screenshot_3.jpg`) — Least-Privilege S3 Prefix JSON Policy:** Authored the two-statement JSON policy with `ListOnlyOurPrefix` (`s3:ListBucket` on `YOUR-BUCKET-NAME` conditioned on `s3:prefix` matching `["team-a/*", "team-a/"]`) and `ReadWriteOurPrefixOnly` (`s3:GetObject` and `s3:PutObject` on `YOUR-BUCKET-NAME/team-a/*`). Moved to **Review and create** to name and save it.
* **Image 4 (`evidence/Screenshot_4.jpg`) — Missing Policy Name Validation Error:** Reached **Review and create** and saw `Failed to create policy. Policy name is required.` because the **Policy name** field was still empty. Fixed by entering `LabTeamAS3ReadWritePolicy` (`Image 5`).
* **Image 5 (`evidence/Screenshot_5.jpg`) — Policy Named & Permissions Reviewed:** Entered `LabTeamAS3ReadWritePolicy` in **Policy name** and confirmed the S3 `Limited: List, Read, Write` summary and `s3:prefix` condition (`team-a/*,team-a/`) before creating the policy and attaching it to the IAM role.
* **Image 6 (`evidence/Screenshot_6.jpg`) — IAM Role & Attached Policy (`LabTeamAS3Role`):** Opened `LabTeamAS3Role` (`arn:aws:iam::646237135426:role/LabTeamAS3Role`) and verified `LabTeamAS3ReadWritePolicy` appeared under **Permissions policies (1)**. Opened the **IAM Policy simulator** next to evaluate permissions.
* **Image 7 (`evidence/Screenshot_7.jpg`) — Policy Simulator Identity Selection & Menu:** Selected `LabTeamAS3Role` under **Identities (1)**, confirmed `LabTeamAS3ReadWritePolicy` was checked under **Identity-based policies (1/1)**, and opened the identity three-dot menu (`Add identity` / `Remove identity`). Closed the menu and moved to adding S3 actions.
* **Image 8 (`evidence/Screenshot_8.jpg`) — Policy Simulator Clean Baseline:** Confirmed `LabTeamAS3Role` and `LabTeamAS3ReadWritePolicy` were active with `Simulation results for LabTeamAS3Role (0)` before adding actions. Clicked **Add actions** to choose S3 operations.
* **Image 9 (`evidence/Screenshot_9.jpg`) — Policy Simulator Queued S3 Actions:** Added `GetObject`, `PutObject`, and `DeleteObject` under **Simulation results for LabTeamAS3Role (3)**, each showing `1 condition` prior to running the simulation (`Result` still `-` before clicking **Simulate**). Ran simulation to check allowed actions vs. implicit denials.
* **Image 10 (`evidence/Screenshot_10.jpg`) — S3 Object Upload Verification & Teardown:** Uploaded `test.txt.docx` (`12.9 KB`) to `s3://iam-lab-project1-yourinitials-1210` and verified `Upload succeeded` (`100.00%`, `0 failed`). Deleted test objects, the S3 bucket, the IAM role, and the policy afterward to keep spend at `$0.00`.
