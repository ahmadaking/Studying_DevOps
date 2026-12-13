# Lab 01 — IAM Users and Groups with Terraform

## Overview

This lab demonstrates how to manage AWS IAM users, groups, and group-level permissions using Terraform.

The goal is to establish a basic identity management structure for a development team while following Infrastructure as Code (IaC) practices.

## Architecture

The lab provisions the following IAM resources:

- Two IAM users representing development team members.
- An IAM group named `developers`.
- Group membership managed through Terraform.
- The AWS-managed `ReadOnlyAccess` policy attached to the group.

### Access Model

Both users inherit the permissions assigned to the `developers` group.

```javascript
developer-ahmad ──┐
                  ├── developers group ── ReadOnlyAccess
developer-sami ───┘
```

## Terraform Concepts Covered

- `aws_iam_user`
- `aws_iam_group`
- `aws_iam_group_membership`
- `aws_iam_group_policy_attachment`
- `for_each` with a `set(string)` variable
- Input variable validation
- Terraform outputs
- AWS provider configuration and default tags

## Project Structure

```javascript
01-iam-users-groups/
├── main.tf
├── variables.tf
├── outputs.tf
├── providers.tf
├── versions.tf
├── .terraform.lock.hcl
└── README.md
```

## Configuration

The lab uses the following default configuration:

| Setting         | Value                               |
| --------------- | ----------------------------------- |
| AWS Region      | `eu-central-1`                      |
| IAM Group       | `developers`                        |
| IAM Users       | `developer-ahmad`, `developer-sami` |
| Attached Policy | `ReadOnlyAccess`                    |
| IaC Tool        | Terraform                           |

Usernames and the AWS region can be customized through input variables.

## Deployment Workflow

Initialize Terraform:

```javascript
terraform init
```

Validate the configuration:

```javascript
terraform validate
```

Review the proposed changes:

```javascript
terraform plan
```

Apply changes only after reviewing the plan and confirming the target AWS account:

```javascript
terraform apply
```

Destroy lab resources when they are no longer required:

```javascript
terraform destroy
```

## Security Considerations

- The AWS-managed `ReadOnlyAccess` policy provides broad read-only permissions across AWS services. It is used here for demonstration, not as a least-privilege production policy.
- IAM users are created without access keys or console passwords.
- Permissions are assigned at the group level rather than individually.
- Terraform state files, variable files, and execution plans must not be committed to version control.
- The `.terraform.lock.hcl` file should be committed to ensure consistent provider dependency selection.

## Outputs

The lab exposes:

- `developers_group_name`
- `developer_usernames`

## Disclaimer

This lab is intended for educational purposes. Review all planned IAM changes before applying them to an AWS account. Do not use broad permissions in production without evaluating the principle of least privilege.
