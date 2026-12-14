# Lab 02 — Customer-Managed IAM Policy & Least Privilege

## Overview

This lab demonstrates how to design, deploy, and validate a customer-managed AWS IAM policy using Terraform.

The scenario grants an existing IAM group named `developers` read-only access to a designated Amazon S3 prefix:

```text
iam-lab-02/
```

The policy follows the principle of **Least Privilege** by granting only the required S3 actions on explicitly scoped resources.

Beyond the Terraform implementation, this lab explores realistic authorization and troubleshooting scenarios involving IAM policy evaluation, AWS Organizations Service Control Policies (SCPs), and request context.

The lab was initially investigated in an AWS Management Account and subsequently rebuilt in a dedicated AWS Development Account to provide a separate environment for hands-on testing.

> **Learning approach:** This lab documents both successful configurations and unexpected authorization results. The goal is to understand how AWS evaluates permissions, not simply to make a policy deployment succeed.

---

## Learning Objectives

By completing this lab, you will learn how to:

- Understand the structure and evaluation of AWS IAM policy documents.
- Distinguish between bucket-level and object-level S3 permissions.
- Understand the difference between S3 bucket ARNs and object ARNs.
- Restrict `s3:ListBucket` using the `s3:prefix` condition key.
- Scope `s3:GetObject` to a specific S3 object prefix.
- Create a customer-managed IAM policy using Terraform.
- Attach a policy to an existing IAM group.
- Apply least-privilege access controls.
- Understand the interaction between IAM policies and AWS Organizations SCPs.
- Investigate `explicitDeny`, `implicitDeny`, and `allowed` authorization results.
- Use the IAM Policy Simulator to validate permissions and request context.
- Separate historical experiments from a dedicated development environment.

---

## Architecture

### Architecture Diagram

The diagram illustrates the Terraform-managed resources, IAM identity relationships, S3 access boundaries, and authorization validation workflow.

![AWS IAM Lab 02 Architecture](docs/architecture/lab-02-iam-architecture.png)

**Source:** `docs/architecture/lab-02-iam-architecture.mmd`

### High-Level Authorization Flow

1. Terraform provisions the S3 bucket, public access block, customer-managed policy, and group attachment in the Development Account.
2. The existing `developers` IAM group receives the customer-managed policy.
3. Group members inherit the permissions granted by the attached policy.
4. S3 bucket listing is restricted using the `s3:prefix` condition.
5. Object retrieval is restricted to objects under `iam-lab-02/`.
6. AWS Organizations SCPs provide an additional organization-level permissions boundary.
7. The IAM Policy Simulator evaluates the policy together with the relevant request context.

---

## AWS Environments

This project contains two separate implementations. Their configurations, accounts, regions, resources, and Terraform state must not be treated as interchangeable.

### 1. Original Management Account Experiment

| Property | Value |
|---|---|
| Account | AWS Management Account |
| Account ID | `628779706092` |
| Region | `eu-central-1` |
| Terraform Profile | `aws-saa` |
| IAM Group | `developers` |
| S3 Bucket | `expert-devops-directive-tf-state-euc1` |

The original experiment used the existing `developers` group and an S3 bucket that also serves as Terraform state storage.

During authorization testing, the IAM Policy Simulator returned `explicitDeny` for the tested object access scenarios.

The investigation did not establish a definitive root cause for those results.

**Important:** These historical results are retained as troubleshooting evidence. They must not be presented as successfully resolved or attributed to the later Development Account implementation.

### 2. Dedicated Development Account Rebuild

| Property | Value |
|---|---|
| Account | AWS-Dev-Lab |
| Account ID | `045337874401` |
| Region | `eu-north-1` |
| Terraform Profile | `aws-dev` |
| IAM Group | `developers` |
| IAM Policy | `developers-s3-iam-lab-02-read-only` |
| S3 Bucket | `aws-iam-lab-02-dev-045337874401-ff9dcbfbdcd6c2be742c20ca80` |

The lab was rebuilt in the dedicated Development Account to provide an isolated environment for subsequent IAM experimentation.

The Development Account is subject to AWS Organizations region restrictions. The selected region for this implementation is `eu-north-1`.

The Terraform configuration reads the existing IAM group rather than creating another group.

The Development Account implementation is located at:

```text
dev-lab/02-customer-managed-policy/
```

---

## IAM Policy Design

The customer-managed policy grants two permissions.

### 1. `s3:ListBucket`

This is a bucket-level permission.

It uses the bucket ARN:

```text
arn:aws:s3:::bucket-name
```

The policy restricts listing through the `s3:prefix` condition:

```json
{
  "Effect": "Allow",
  "Action": "s3:ListBucket",
  "Resource": "arn:aws:s3:::bucket-name",
  "Condition": {
    "StringLike": {
      "s3:prefix": [
        "iam-lab-02/",
        "iam-lab-02/*"
      ]
    }
  }
}
```

This limits the permitted listing requests to the designated prefix.

### 2. `s3:GetObject`

This is an object-level permission.

It uses an object ARN:

```text
arn:aws:s3:::bucket-name/iam-lab-02/*
```

This grants object retrieval only for objects under the designated prefix.

### Permission Matrix

| Action | Resource Scope | Expected Result |
|---|---|---|
| `s3:ListBucket` | Specific bucket and allowed prefix | Allow |
| `s3:GetObject` | `iam-lab-02/*` | Allow |
| `s3:PutObject` | Not granted | Not allowed by this policy |
| `s3:DeleteObject` | Not granted | Not allowed by this policy |
| `s3:GetObjectVersion` | Not granted | Not allowed by this policy |

**Note:** "Not granted" means this policy does not provide the permission. Other identity policies or applicable resource policies may affect the final authorization result. Explicit denies and organization-level restrictions can also override an allow.

---

## Terraform Implementation

### Terraform Resources

The Development Account configuration manages the following resources:

| Terraform Resource | Purpose |
|---|---|
| `data.aws_iam_group.developers` | Reads the existing IAM group |
| `data.aws_iam_policy_document.developers_s3_read` | Builds the IAM policy document |
| `aws_iam_policy.developers_s3_read` | Creates the customer-managed IAM policy |
| `aws_iam_group_policy_attachment.developers_s3_read` | Attaches the policy to the existing group |
| `aws_s3_bucket.iam_lab` | Creates the dedicated lab bucket |
| `aws_s3_bucket_public_access_block.iam_lab` | Enables S3 public access protections |

### Directory Structure

```text
02-customer-managed-policy/
├── README.md
├── main.tf
├── outputs.tf
├── providers.tf
├── variables.tf
├── versions.tf
├── docs/
│   └── architecture/
│       ├── lab-02-iam-architecture.mmd
│       ├── lab-02-iam-architecture.png
│       └── lab-02-iam-architecture.svg
└── troubleshooting/
    └── Practical Testing & Troubleshooting Log.md
```

The dedicated Development Account configuration is maintained separately:

```text
dev-lab/
└── 02-customer-managed-policy/
    ├── main.tf
    ├── outputs.tf
    ├── providers.tf
    ├── variables.tf
    └── versions.tf
```

---

## Deployment

The following commands apply to the dedicated Development Account implementation.

Navigate to its Terraform directory:

```bash
cd dev-lab/02-customer-managed-policy
```

### 1. Verify the AWS Identity

```bash
aws sts get-caller-identity --profile aws-dev
```

Confirm that the returned account ID is:

```text
045337874401
```

### 2. Initialize Terraform

```bash
terraform init
```

### 3. Format and Validate

```bash
terraform fmt -recursive
terraform validate
```

### 4. Review the Execution Plan

```bash
terraform plan
```

Review the proposed resource changes before proceeding.

### 5. Apply the Configuration

```bash
terraform apply
```

Do not apply the configuration without reviewing the plan and confirming the AWS account and region.

### 6. Review Outputs

```bash
terraform output
```

The Development Account implementation exposes the bucket name, permitted prefix, policy ARN, policy name, and IAM group name.

> The original Management Account configuration must be operated separately using its own Terraform directory, AWS profile, and state. Do not reuse the Development Account commands or state for that implementation.

---

## Testing and Validation

The IAM Policy Simulator was used to validate the Development Account policy behavior.

The tests included both permitted and restricted S3 access scenarios.

### Development Account — Recorded Simulator Results

| Test | Request | Result |
|---|---|---|
| 1 | `s3:GetObject` inside `iam-lab-02/` | `allowed` |
| 2 | `s3:GetObject` outside the allowed prefix | `implicitDeny` |
| 3 | `s3:ListBucket` with `iam-lab-02/` | `allowed` |
| 4 | `s3:ListBucket` with `iam-lab-02-outside/` | `implicitDeny` |

### Important Authorization Context

The Development Account investigation demonstrated that the `aws:RequestedRegion` request context was required to reproduce the expected authorization result in the IAM Policy Simulator.

With the appropriate context:

```text
aws:RequestedRegion = eu-north-1
```

the permitted `s3:GetObject` request returned `allowed`.

Without the required context, the simulator initially returned an unexpected `explicitDeny` result.

This illustrates why authorization testing must account for applicable condition keys and organization-level restrictions.

### Validation Status

- [x] Terraform deployment completed in the Development Account.
- [x] Customer-managed IAM policy created.
- [x] Policy attached to the existing `developers` group.
- [x] S3 bucket created with Public Access Block enabled.
- [x] Allowed-prefix simulator tests recorded.
- [x] Restricted-prefix simulator tests recorded.
- [ ] End-to-end access testing using actual developer credentials.
- [ ] Final resource cleanup verification.

**Important:** IAM Policy Simulator results are not a substitute for end-to-end S3 access tests using the actual developer identity and credentials.

---

## Troubleshooting Documentation

The implementation and investigation generated several useful troubleshooting scenarios.

The detailed record includes:

- Commands used during the investigation.
- Actual command outputs and observed behavior.
- IAM user and group permission inspection.
- IAM policy evaluation and simulator results.
- AWS Organizations and SCP investigation.
- Region restriction investigation.
- Missing request context troubleshooting.
- Management Account versus Development Account findings.
- Security considerations and lessons learned.

See:

[Practical Testing & Troubleshooting Log](troubleshooting/Practical%20Testing%20%26%20Troubleshooting%20Log.md)

This document is the detailed technical record. The current README intentionally provides a high-level summary rather than duplicating every command and investigation.

---

## Security Best Practices

- Apply least-privilege permissions by restricting both actions and resources.
- Prefer group-based permission management where appropriate.
- Avoid granting general S3 access when a specific prefix is sufficient.
- Understand the distinction between bucket-level and object-level permissions.
- Enable S3 Block Public Access settings.
- Keep Terraform state files out of source control.
- Never expose Terraform state buckets or state objects to developer groups.
- Avoid storing sensitive data or credentials in test objects.
- Verify the active AWS account and region before applying Terraform.
- Use a dedicated development account for experimentation whenever possible.
- Consider all applicable IAM policies, permissions boundaries, resource policies, SCPs, and request context when troubleshooting authorization.

### Terraform State Protection

The original Management Account experiment used an existing S3 bucket that also stores Terraform state.

This is a particularly important security consideration: granting developers read access to a general-purpose bucket that contains Terraform state could expose infrastructure configuration and potentially sensitive values.

The Development Account rebuild uses a dedicated lab bucket to separate the S3 access-control exercise from the Terraform state bucket.

---

## Cleanup

Cleanup must be performed separately for each environment.

### Development Account

Navigate to:

```bash
cd dev-lab/02-customer-managed-policy
```

Review the resources that Terraform intends to remove:

```bash
terraform plan -destroy
```

Before destroying the lab, remove the test objects from the dedicated S3 bucket. Terraform cannot delete a non-empty bucket by default.

After confirming that the bucket contains no objects that need to be retained:

```bash
terraform destroy
```

This configuration manages the dedicated S3 bucket, its Public Access Block configuration, the customer-managed IAM policy, and its group attachment.

It reads the existing `developers` IAM group and does not manage or delete the IAM users or group itself.

### Management Account

Do not run the Development Account cleanup commands against the Management Account.

Review its Terraform state and resources separately before making any changes. In particular, do not delete or modify the shared Terraform state bucket as part of this lab.

---

## Key Takeaways

This lab demonstrates that implementing IAM permissions is only one part of AWS access control.

A reliable authorization workflow also requires understanding:

1. How identity-based policies define permitted actions and resources.
2. How S3 bucket and object permissions differ.
3. How condition keys constrain requests.
4. How AWS Organizations SCPs affect effective permissions.
5. Why request context matters during policy evaluation.
6. How to distinguish an explicit deny from an implicit deny.
7. Why simulator results should be followed by real identity-based access testing.

**The objective is not just to create an IAM policy with Terraform. It is to learn how to design, validate, and troubleshoot AWS authorization systematically.**