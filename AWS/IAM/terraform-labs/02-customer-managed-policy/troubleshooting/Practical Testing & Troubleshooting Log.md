# Lab 02 — Customer-Managed IAM Policy

## Practical Implementation, Command Reference & Troubleshooting Log

**Project:** AWS IAM Portfolio  
**Lab:** 02 — Customer-Managed IAM Policy  
**IAM Group:** `developers`  
**Policy:** `developers-s3-iam-lab-02-read-only`  
**Documentation Status:** In Progress

> **Evidence convention**
>
> - **Executed — Recorded:** The exact command and result are available in the original execution log.
> - **Executed — Result Recorded:** The operation and its actual result are known, but the exact original command line is not preserved in the available record.
> - **Reproducible Command:** A command reconstructed from the recorded test parameters. It is provided to reproduce the test, not claimed to be the exact original command.
> - **Pending:** Not yet executed or not yet verified.

---

# 1. Lab Overview

## 1.1 Objective

Create a Customer-Managed IAM Policy that grants developers read-only access to a specific S3 bucket prefix.

The policy should allow:

- `s3:ListBucket` for the `iam-lab-02/` prefix.
- `s3:GetObject` for objects under `iam-lab-02/`.

It should not grant:

- Object access outside the approved prefix.
- Object uploads.
- Object deletion.
- Bucket configuration changes.

## 1.2 Learning Outcomes

By completing this lab, you should understand:

1. Customer-Managed IAM Policies.
2. IAM group-based permission management.
3. S3 bucket-level versus object-level permissions.
4. IAM policy evaluation.
5. Explicit Deny versus Implicit Deny.
6. AWS Organizations SCPs.
7. Region-based authorization conditions.
8. IAM Policy Simulator context values.
9. Terraform data sources and resources.
10. Practical authorization testing.

## 1.3 Environments

The lab contains two separate implementations.

| Environment | Account ID | Region | Profile |
|---|---|---|---|
| Management Account | `628779706092` | `eu-central-1` | `aws-saa` |
| AWS-Dev-Lab | `045337874401` | `eu-north-1` | `aws-dev` |

The Management Account experiment is retained as historical troubleshooting evidence. The Development Account contains the rebuilt lab.

---

# 2. Initial Management Account Investigation

## 2.1 Verify the Current AWS Identity

**Objective:** Confirm which AWS account and identity are being used before executing commands.

**Executed — Recorded**

```bash
aws sts get-caller-identity \
  --profile aws-saa
```

The original investigation used the `aws-saa` profile.

**Expected fields:**

```json
{
  "UserId": "...",
  "Account": "628779706092",
  "Arn": "..."
}
```

**Explanation:**

- `UserId` identifies the authenticated principal.
- `Account` identifies the AWS account.
- `Arn` identifies the IAM user or assumed role.

**Best Practice:** Always verify the account before running commands that create, modify, or delete resources.

## 2.2 Create Local Test Objects

**Executed — Recorded**

```bash
printf "Allowed test object\n" > allowed-test.txt
printf "Denied test object\n" > denied-test.txt
```

These files represent two different authorization scenarios:

| File | Intended location |
|---|---|
| `allowed-test.txt` | `iam-lab-02/` |
| `denied-test.txt` | `iam-lab-02-outside/` |

## 2.3 Upload the Allowed Object

**Executed — Recorded**

```bash
aws s3 cp allowed-test.txt \
  s3://expert-devops-directive-tf-state-euc1/iam-lab-02/allowed-test.txt \
  --profile aws-saa
```

**Actual output:**

```text
upload: ./allowed-test.txt to s3://expert-devops-directive-tf-state-euc1/iam-lab-02/allowed-test.txt
```

## 2.4 Upload the Restricted Object

**Executed — Recorded**

```bash
aws s3 cp denied-test.txt \
  s3://expert-devops-directive-tf-state-euc1/iam-lab-02-outside/denied-test.txt \
  --profile aws-saa
```

**Actual output:**

```text
upload: ./denied-test.txt to s3://expert-devops-directive-tf-state-euc1/iam-lab-02-outside/denied-test.txt
```

**Explanation:**

Both uploads succeeded because they were executed using the administrative `aws-saa` profile.

This confirms that the test objects were created. It does not prove that either developer can access them.

**Security warning:** This original bucket was also used for Terraform remote state. Do not use a Terraform state bucket as an application access target in future labs.

---

# 3. Inspect IAM Users and Permissions

## 3.1 List IAM Users

**Executed — Recorded**

```bash
aws iam list-users \
  --query 'Users[].UserName' \
  --output table \
  --profile aws-saa
```

**Actual output:**

```text
---------------------
|     ListUsers     |
+-------------------+
|  AhmadExpert      |
|  developer-ahmad  |
|  developer-sami   |
+-------------------+
```

The two test users were:

- `developer-ahmad`
- `developer-sami`

## 3.2 Check Attached Policies for developer-ahmad

**Executed — Recorded**

```bash
aws iam list-attached-user-policies \
  --user-name developer-ahmad \
  --profile aws-saa
```

**Actual output:**

```json
{
    "AttachedPolicies": []
}
```

## 3.3 Check Inline Policies for developer-ahmad

**Executed — Recorded**

```bash
aws iam list-user-policies \
  --user-name developer-ahmad \
  --profile aws-saa
```

**Actual output:**

```json
{
    "PolicyNames": []
}
```

## 3.4 Check Attached Policies for developer-sami

**Executed — Recorded**

```bash
aws iam list-attached-user-policies \
  --user-name developer-sami \
  --profile aws-saa
```

**Actual output:**

```json
{
    "AttachedPolicies": []
}
```

## 3.5 Check Inline Policies for developer-sami

**Executed — Recorded**

```bash
aws iam list-user-policies \
  --user-name developer-sami \
  --profile aws-saa
```

**Actual output:**

```json
{
    "PolicyNames": []
}
```

## 3.6 Verify Group Membership

### developer-ahmad

**Executed — Recorded**

```bash
aws iam list-groups-for-user \
  --user-name developer-ahmad \
  --profile aws-saa
```

**Actual output:**

```json
{
    "Groups": [
        {
            "Path": "/",
            "GroupName": "developers",
            "GroupId": "AGPAZEZRQ43WAQK4JZQG7",
            "Arn": "arn:aws:iam::628779706092:group/developers",
            "CreateDate": "2026-12-13T15:09:32+00:00"
        }
    ]
}
```

### developer-sami

**Executed — Recorded**

```bash
aws iam list-groups-for-user \
  --user-name developer-sami \
  --profile aws-saa
```

**Actual output:**

```json
{
    "Groups": [
        {
            "Path": "/",
            "GroupName": "developers",
            "GroupId": "AGPAZEZRQ43WAQK4JZQG7",
            "Arn": "arn:aws:iam::628779706092:group/developers",
            "CreateDate": "2026-12-13T15:09:32+00:00"
        }
    ]
}
```

**Conclusion:**

Both users belong to the `developers` group. Neither user had additional user-level managed or inline policies identified by the checks above.

**Best Practice:** Check all relevant permission sources before concluding that a group policy is responsible for an authorization decision.

---

# 4. Verify the Group Policy Attachment

**Executed — Recorded**

```bash
aws iam list-attached-group-policies \
  --group-name developers \
  --profile aws-saa
```

**Actual output:**

```json
{
    "AttachedPolicies": [
        {
            "PolicyName": "developers-s3-iam-lab-02-read-only",
            "PolicyArn": "arn:aws:iam::628779706092:policy/developers-s3-iam-lab-02-read-only"
        }
    ]
}
```

**Conclusion:** The customer-managed policy was attached to the `developers` group.

This verifies the attachment, but it does not prove that the effective permission allows the requested S3 operation.

---

# 5. Initial IAM Policy Simulator Tests — Management Account

## 5.1 Test GetObject Inside the Allowed Prefix

**Principal:**

```text
arn:aws:iam::628779706092:user/developer-ahmad
```

**Executed — Recorded**

```bash
aws iam simulate-principal-policy \
  --policy-source-arn arn:aws:iam::628779706092:user/developer-ahmad \
  --action-names s3:GetObject \
  --resource-arns arn:aws:s3:::expert-devops-directive-tf-state-euc1/iam-lab-02/allowed-test.txt \
  --profile aws-saa
```

**Actual decision:**

```text
EvalDecision: explicitDeny
MatchedStatements: []
MissingContextValues: []
AllowedByOrganizations: false
```

The full response showed:

```json
{
    "EvaluationResults": [
        {
            "EvalActionName": "s3:GetObject",
            "EvalResourceName": "arn:aws:s3:::expert-devops-directive-tf-state-euc1/iam-lab-02/allowed-test.txt",
            "EvalDecision": "explicitDeny",
            "MatchedStatements": [],
            "MissingContextValues": [],
            "OrganizationsDecisionDetail": {
                "AllowedByOrganizations": false
            },
            "EvalDecisionDetails": {},
            "ResourceSpecificResults": [
                {
                    "EvalResourceName": "arn:aws:s3:::expert-devops-directive-tf-state-euc1/iam-lab-02/allowed-test.txt",
                    "EvalResourceDecision": "explicitDeny"
                }
            ]
        }
    ]
}
```

**Expected:** `allowed`

**Actual:** `explicitDeny`

## 5.2 Test GetObject Outside the Allowed Prefix

**Executed — Recorded**

```bash
aws iam simulate-principal-policy \
  --policy-source-arn arn:aws:iam::628779706092:user/developer-ahmad \
  --action-names s3:GetObject \
  --resource-arns arn:aws:s3:::expert-devops-directive-tf-state-euc1/iam-lab-02-outside/denied-test.txt \
  --profile aws-saa
```

**Actual decision:**

```text
EvalDecision: explicitDeny
MatchedStatements: []
MissingContextValues: []
AllowedByOrganizations: false
```

**Expected:** Denied

**Actual:** `explicitDeny`

The outside-prefix denial was consistent with the intended restriction. However, the allowed object was also denied, so the policy behavior was not yet validated.

## 5.3 Interpret the Results

Important simulator fields:

| Field | Meaning |
|---|---|
| `EvalDecision` | Final decision returned by the simulator |
| `MatchedStatements` | Statements identified as matching the request |
| `MissingContextValues` | Context values required but not supplied |
| `AllowedByOrganizations` | Organizations-level evaluation result |

**Important distinction:**

- `allowed`: an applicable Allow was found and no overriding Deny prevented access.
- `implicitDeny`: no applicable Allow granted the requested permission.
- `explicitDeny`: an explicit Deny was evaluated and overrides an Allow.

**Troubleshooting status:** The root cause of the original Management Account simulator result was not conclusively established.

Do not attribute this result to the later Development Account missing-context issue.

---

# 6. Management Account Permissions Boundary Investigation

## 6.1 Inspect the IAM User

**Executed — Recorded**

```bash
aws iam get-user \
  --user-name developer-ahmad \
  --profile aws-saa
```

**Actual result:**

The returned `User` object did not contain a `PermissionsBoundary` field.

**Conclusion:** `developer-ahmad` did not have a permissions boundary attached.

This eliminated the user's permissions boundary as the cause of the observed denial.

---

# 7. Management Account SCP Investigation

## 7.1 Inspect SCPs Directly Attached to the Account

**Executed — Recorded**

```bash
aws organizations list-policies-for-target \
  --target-id 628779706092 \
  --filter SERVICE_CONTROL_POLICY \
  --profile aws-saa
```

**Actual output:**

```json
{
    "Policies": [
        {
            "Id": "p-FullAWSAccess",
            "Arn": "arn:aws:organizations::aws:policy/service_control_policy/p-FullAWSAccess",
            "Name": "FullAWSAccess",
            "Description": "Allows access to every operation",
            "Type": "SERVICE_CONTROL_POLICY",
            "AwsManaged": true
        }
    ]
}
```

**Initial conclusion:**

The Management Account had the AWS-managed `FullAWSAccess` SCP directly attached.

However, this command only inspected policies directly attached to the account. It did not establish the complete organization hierarchy.

## 7.2 Inspect Organization Details

The following commands were listed as pending in the original troubleshooting log:

```bash
aws organizations describe-organization \
  --profile aws-saa
```

```bash
aws organizations list-parents \
  --child-id 628779706092 \
  --profile aws-saa
```

These commands should be treated as pending in the original Management Account investigation unless their actual outputs are separately recorded.

## 7.3 Important Management Account Limitation

SCPs do not restrict principals in the AWS Organizations Management Account.

Therefore, an SCP explanation must not be applied to Management Account authorization results in the same way as a member account.

**Historical result:** The original Management Account `explicitDeny` remained unresolved.

---

# 8. Development Account Architecture

## 8.1 Organization Structure

| Account | Account ID | Role |
|---|---|---|
| Management Account | `628779706092` | Organization management |
| AWS-Dev-Lab | `045337874401` | Development and experiments |
| Delegated Administrator | `752393545399` | Delegated administration |

Organization ID:

```text
o-tsh50789qx
```

## 8.2 Verify the Development Account Identity

**Executed — Result Recorded**

```bash
aws sts get-caller-identity \
  --profile aws-dev
```

The returned account ID was:

```text
045337874401
```

The `aws-dev` profile uses IAM Identity Center credentials.

**Best Practice:** Confirm the account ID before every Terraform deployment.

## 8.3 Region Restriction

The organization has a region restriction SCP:

```text
AdvancedModeRegionRestrictionSecurityControlPolicy
```

The relevant Development Account region is:

```text
eu-north-1
```

The `eu-central-1` region is outside the permitted region set for the applicable region restriction.

**Best Practice:** Use the approved region consistently in both the AWS CLI profile and Terraform provider.

---

# 9. IAM Identity Center Configuration

## 9.1 Configuration Summary

| Component | Value |
|---|---|
| Identity | `ahmad.samir` |
| Group | `AWS-DevOps-Lab-Admins` |
| Permission Set | `AdministratorAccess` |
| Target Account | `045337874401` |
| Permission Set Session | 12 hours |
| Portal Session | 90 days |

The Identity Center organization instance is owned by the Management Account.

The Development Account administrator accesses AWS through the `aws-dev` profile.

## 9.2 Verify the Active Session

**Executed — Result Recorded**

```bash
aws sts get-caller-identity \
  --profile aws-dev
```

Expected account:

```text
045337874401
```

**Important distinction:**

`ahmad.samir` is the workforce identity used for administration.

`developer-ahmad` is the IAM user whose permissions are being simulated.

The administrator's access must not be mistaken for the developer's permissions.

---

# 10. Rebuild Lab 02 in AWS-Dev-Lab

## 10.1 Directory

```text
AWS/IAM/terraform-labs/dev-lab/02-customer-managed-policy
```

The original Management Account lab remains separate:

```text
AWS/IAM/terraform-labs/02-customer-managed-policy
```

Do not share Terraform state between these two environments.

## 10.2 Terraform Provider

The Development Account provider configuration:

```hcl
provider "aws" {
  profile = "aws-dev"
  region  = "eu-north-1"
}
```

## 10.3 Read the Existing Developers Group

The `developers` group was created by Lab 01.

Lab 02 reads it using a Terraform data source:

```hcl
data "aws_iam_group" "developers" {
  group_name = "developers"
}
```

**Explanation:**

- `resource` creates and manages an object.
- `data` reads an existing object.
- Lab 02 must not create a duplicate group already managed by Lab 01.

## 10.4 Terraform Deployment

**Executed — Result Recorded**

From the Development Account Lab 02 directory:

```bash
terraform plan
```

Review the planned changes before applying.

The deployment was then executed:

```bash
terraform apply
```

**Actual result:**

```text
aws_s3_bucket.iam_lab: Creation complete
aws_s3_bucket_public_access_block.iam_lab: Creation complete
aws_iam_policy.developers_s3_read: Creation complete
aws_iam_group_policy_attachment.developers_s3_read: Creation complete

Apply complete! Resources: 4 added, 0 changed, 0 destroyed.
```

## 10.5 Terraform State Verification

**Executed — Result Recorded**

```bash
terraform state list
```

**Actual output:**

```text
data.aws_iam_group.developers
data.aws_iam_policy_document.developers_s3_read
aws_iam_group_policy_attachment.developers_s3_read
aws_iam_policy.developers_s3_read
aws_s3_bucket.iam_lab
aws_s3_bucket_public_access_block.iam_lab
```

## 10.6 Terraform Outputs

**Executed — Result Recorded**

```bash
terraform output
```

**Actual output:**

```text
allowed_s3_bucket = "aws-iam-lab-02-dev-045337874401-ff9dcbfbdcd6c2be742c20ca80"

allowed_s3_prefix = "iam-lab-02/"

custom_policy_arn = "arn:aws:iam::045337874401:policy/developers-s3-iam-lab-02-read-only"

custom_policy_name = "developers-s3-iam-lab-02-read-only"

iam_group_name = "developers"
```

## 10.7 Created Resources

| Resource | Name |
|---|---|
| S3 bucket | `aws-iam-lab-02-dev-045337874401-ff9dcbfbdcd6c2be742c20ca80` |
| IAM policy | `developers-s3-iam-lab-02-read-only` |
| IAM group | Existing `developers` |
| Group policy attachment | `developers_s3_read` |

---

# 11. Verify the Development Account Deployment

## 11.1 Verify the Group Policy Attachment

**Executed — Result Recorded**

The policy attachment was inspected using AWS IAM.

Reproducible command:

```bash
aws iam list-attached-group-policies \
  --group-name developers \
  --profile aws-dev
```

**Actual output:**

```json
{
  "AttachedPolicies": [
    {
      "PolicyName": "developers-s3-iam-lab-02-read-only",
      "PolicyArn": "arn:aws:iam::045337874401:policy/developers-s3-iam-lab-02-read-only"
    }
  ]
}
```

## 11.2 Verify the S3 Public Access Block

The bucket-level configuration was verified.

**Actual result:**

```json
{
  "PublicAccessBlockConfiguration": {
    "BlockPublicAcls": true,
    "IgnorePublicAcls": true,
    "BlockPublicPolicy": true,
    "RestrictPublicBuckets": true
  }
}
```

Reproducible command:

```bash
aws s3api get-public-access-block \
  --bucket aws-iam-lab-02-dev-045337874401-ff9dcbfbdcd6c2be742c20ca80 \
  --profile aws-dev \
  --region eu-north-1
```

## 11.3 Verify Policy Metadata

Recorded policy details:

| Property | Value |
|---|---|
| Policy ID | `ANPAQVDSZB7QRHQF7DTIE` |
| Default Version | `v1` |
| Attachment Count | `1` |
| Is Attachable | `true` |
| Environment | Development |
| Managed By | Terraform |

The policy description was:

```text
Allow developers to list and read objects only within the designated S3 prefix.
```

---

# 12. Create Development Account Test Objects

## 12.1 Bucket

```text
aws-iam-lab-02-dev-045337874401-ff9dcbfbdcd6c2be742c20ca80
```

## 12.2 Allowed Object

```text
s3://aws-iam-lab-02-dev-045337874401-ff9dcbfbdcd6c2be742c20ca80/iam-lab-02/allowed-test.txt
```

## 12.3 Restricted Object

```text
s3://aws-iam-lab-02-dev-045337874401-ff9dcbfbdcd6c2be742c20ca80/iam-lab-02-outside/denied-test.txt
```

The files were uploaded using the administrative `aws-dev` profile.

**Executed — Result Recorded**

The uploads returned successful responses and reported:

```text
ServerSideEncryption: AES256
```

This confirms that SSE-S3 encryption was reported for the uploaded objects.

**Important:** These uploads were performed by the administrator. They do not demonstrate developer permissions.

---

# 13. IAM Policy Simulator — Development Account

## 13.1 Simulated Principal

```text
arn:aws:iam::045337874401:user/developer-ahmad
```

## 13.2 First Simulation: Missing Region Context

The first Development Account simulation for the allowed object returned:

```text
EvalDecision: explicitDeny
MatchedStatements: []
AllowedByOrganizations: false
```

This result was unexpected.

## 13.3 Investigate the Missing Context

The organization has a region-based SCP that evaluates:

```text
aws:RequestedRegion
```

The initial simulation did not include the region context.

The simulator therefore did not have the required request context to evaluate the Region restriction as intended.

## 13.4 Re-run With Region Context

**Reproducible Command**

The following command reproduces the recorded allowed-prefix test using the known principal, bucket, object, and context:

```bash
aws iam simulate-principal-policy \
  --policy-source-arn arn:aws:iam::045337874401:user/developer-ahmad \
  --action-names s3:GetObject \
  --resource-arns arn:aws:s3:::aws-iam-lab-02-dev-045337874401-ff9dcbfbdcd6c2be742c20ca80/iam-lab-02/allowed-test.txt \
  --context-entries ContextKeyName=aws:RequestedRegion,ContextKeyValues=eu-north-1,ContextKeyType=string \
  --profile aws-dev \
  --region eu-north-1
```

**Actual recorded decision:**

```text
EvalDecision: allowed
AllowedByOrganizations: true
```

The matching statement referenced:

```text
developers-s3-iam-lab-02-read-only
```

## 13.5 Test GetObject Outside the Prefix

**Reproducible Command**

```bash
aws iam simulate-principal-policy \
  --policy-source-arn arn:aws:iam::045337874401:user/developer-ahmad \
  --action-names s3:GetObject \
  --resource-arns arn:aws:s3:::aws-iam-lab-02-dev-045337874401-ff9dcbfbdcd6c2be742c20ca80/iam-lab-02-outside/denied-test.txt \
  --context-entries ContextKeyName=aws:RequestedRegion,ContextKeyValues=eu-north-1,ContextKeyType=string \
  --profile aws-dev \
  --region eu-north-1
```

**Actual recorded decision:**

```text
EvalDecision: implicitDeny
AllowedByOrganizations: true
```

The simulator also returned:

```text
MissingContextValues: ["s3:prefix"]
```

**Important interpretation:**

The `s3:prefix` condition is relevant to the `s3:ListBucket` statement, not the `s3:GetObject` statement.

For `GetObject`, the object ARN determines whether the object matches the allowed resource scope.

Do not interpret the reported missing `s3:prefix` value as evidence that `GetObject` itself is controlled by that condition.

## 13.6 Test ListBucket With Allowed Prefix

**Reproducible Command**

```bash
aws iam simulate-principal-policy \
  --policy-source-arn arn:aws:iam::045337874401:user/developer-ahmad \
  --action-names s3:ListBucket \
  --resource-arns arn:aws:s3:::aws-iam-lab-02-dev-045337874401-ff9dcbfbdcd6c2be742c20ca80 \
  --context-entries ContextKeyName=aws:RequestedRegion,ContextKeyValues=eu-north-1,ContextKeyType=string ContextKeyName=s3:prefix,ContextKeyValues=iam-lab-02/,ContextKeyType=string \
  --profile aws-dev \
  --region eu-north-1
```

**Actual recorded decision:**

```text
EvalDecision: allowed
```

## 13.7 Test ListBucket With Restricted Prefix

**Reproducible Command**

```bash
aws iam simulate-principal-policy \
  --policy-source-arn arn:aws:iam::045337874401:user/developer-ahmad \
  --action-names s3:ListBucket \
  --resource-arns arn:aws:s3:::aws-iam-lab-02-dev-045337874401-ff9dcbfbdcd6c2be742c20ca80 \
  --context-entries ContextKeyName=aws:RequestedRegion,ContextKeyValues=eu-north-1,ContextKeyType=string ContextKeyName=s3:prefix,ContextKeyValues=iam-lab-02-outside/,ContextKeyType=string \
  --profile aws-dev \
  --region eu-north-1
```

**Actual recorded decision:**

```text
EvalDecision: implicitDeny
```

> **Command accuracy note:** The four commands in this section are reproducible command reconstructions from the recorded test parameters and outcomes. They should not be represented as byte-for-byte copies of the original terminal commands unless the original command transcript is available.

## 13.8 Simulator Results Summary

| Test | Actual Result |
|---|---|
| `GetObject` inside allowed prefix | `allowed` |
| `GetObject` outside prefix | `implicitDeny` |
| `ListBucket` with allowed prefix | `allowed` |
| `ListBucket` with restricted prefix | `implicitDeny` |

---

# 14. Troubleshooting: Missing Context Values

## Symptom

The initial Development Account simulation returned:

```text
EvalDecision: explicitDeny
AllowedByOrganizations: false
```

## Investigation

The organization uses a Region restriction based on:

```text
aws:RequestedRegion
```

The initial simulator request did not supply this context value.

## Resolution

The simulation was repeated with:

```text
ContextKeyName=aws:RequestedRegion
ContextKeyValues=eu-north-1
ContextKeyType=string
```

## Verification

The allowed-prefix test returned:

```text
EvalDecision: allowed
AllowedByOrganizations: true
```

## Root Cause

**Confirmed for the initial Development Account simulator issue:** The required region context was missing from the simulation request.

This does not explain the earlier Management Account result.

## Best Practice

When testing policies with conditions:

1. Identify all relevant condition keys.
2. Determine the actual request values.
3. Supply the context values to the simulator.
4. Review `MissingContextValues`.
5. Repeat the simulation with the correct context.

---

# 15. Actual S3 Authorization Testing

## 15.1 Why It Is Still Required

IAM Policy Simulator results do not prove that real S3 API requests will succeed.

A real request may also be affected by resource policies, KMS permissions, session policies, and service-specific authorization behavior.

## 15.2 Required Tests

| Test | Expected Result |
|---|---|
| List `iam-lab-02/` | Allowed |
| Read `allowed-test.txt` | Allowed |
| List `iam-lab-02-outside/` | Denied |
| Read `denied-test.txt` | Denied |
| Upload an object | Denied |
| Delete an object | Denied |

## 15.3 Current Status

**Pending**

The actual developer authorization tests have not yet been completed.

No long-lived access keys should be created solely to complete this exercise without a clear reason.

Use a controlled test authentication method and record the identity used for every request.

---

# 16. Security Best Practices

1. Use least-privilege IAM policies.
2. Prefer group-based permission management.
3. Keep `s3:ListBucket` and `s3:GetObject` resource scopes separate.
4. Keep application buckets separate from Terraform state buckets.
5. Protect Terraform state from developer access.
6. Use IAM Identity Center for workforce administration.
7. Prefer temporary credentials over long-lived access keys.
8. Use dedicated member accounts for development.
9. Verify the AWS account and region before Terraform operations.
10. Do not change SCPs to bypass a lab authorization issue.
11. Enable S3 Block Public Access.
12. Validate simulator results with actual service requests.

---

# 17. Cleanup

## 17.1 Development Account Resources

Lab 02 owns:

- Dedicated S3 bucket.
- Bucket-level Public Access Block.
- Customer-managed IAM policy.
- Group policy attachment.

Lab 01 owns:

- `developers` group.
- `developer-ahmad`.
- `developer-sami`.

Do not destroy Lab 01 resources as part of Lab 02 cleanup.

## 17.2 Review Before Destroy

**Pending**

From the Development Account Lab 02 directory:

```bash
aws sts get-caller-identity \
  --profile aws-dev
```

```bash
terraform plan -destroy
```

Review the plan carefully.

Do not proceed if it includes resources managed by Lab 01 or the Terraform remote state infrastructure.

The test bucket must also be considered before destruction because it contains the two test objects.

## 17.3 Original Management Account

The original Management Account test objects must be handled separately.

Do not delete or modify the Terraform state bucket or its state files.

---

# 18. Final Findings

## Management Account

- IAM group membership verified.
- Customer-managed policy attachment verified.
- User-level attached and inline policies checked.
- No permissions boundary found for `developer-ahmad`.
- Directly attached SCP was `FullAWSAccess`.
- Original simulator tests returned `explicitDeny`.
- Root cause remained unresolved.

## AWS-Dev-Lab

- Dedicated S3 bucket created.
- Public Access Block verified.
- Customer-managed policy created and attached.
- Terraform deployment completed successfully.
- Test objects uploaded.
- Simulator allowed the intended prefix.
- Simulator denied access outside the intended prefix.
- Region context was required to evaluate the region-based SCP correctly.

## Remaining Work

- [ ] Complete actual S3 authorization tests.
- [ ] Record actual developer API responses.
- [ ] Verify upload and delete denial.
- [ ] Review Terraform destroy plan.
- [ ] Clean up Development Account Lab 02 resources.
- [ ] Clean up original Management Account test objects separately.

---

# 19. Command Reference

| Task | Command |
|---|---|
| Verify identity | `aws sts get-caller-identity` |
| List IAM users | `aws iam list-users` |
| List user attached policies | `aws iam list-attached-user-policies` |
| List user inline policies | `aws iam list-user-policies` |
| List user groups | `aws iam list-groups-for-user` |
| List group policies | `aws iam list-attached-group-policies` |
| Inspect IAM user | `aws iam get-user` |
| Inspect SCPs | `aws organizations list-policies-for-target` |
| Simulate permissions | `aws iam simulate-principal-policy` |
| Upload S3 object | `aws s3 cp` |
| Inspect bucket Public Access Block | `aws s3api get-public-access-block` |
| Inspect Terraform state | `terraform state list` |
| Inspect Terraform outputs | `terraform output` |
| Review deployment | `terraform plan` |
| Review destruction | `terraform plan -destroy` |

---

# 20. References

- [IAM User Guide](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html)
- [IAM Policy Evaluation Logic](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html)
- [IAM Policy Simulator](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_testing-policies.html)
- [AWS Organizations SCPs](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html)
- [Amazon S3 Actions and Permissions](https://docs.aws.amazon.com/service-authorization/latest/reference/list_amazons3.html)
- [S3 Block Public Access](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html)
- [AWS IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/what-is.html)
- [Terraform AWS Provider](https://registry.terraform.io/providers/hashicorp/aws/latest/docs)

---

**Document Status:** In Progress

**Management Account:** Historical investigation retained; original simulator root cause unresolved.

**AWS-Dev-Lab:** Terraform deployment and simulator validation completed.

**Pending:** Actual developer S3 authorization testing and cleanup.