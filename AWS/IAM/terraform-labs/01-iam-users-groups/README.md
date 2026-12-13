# AWS Identity and Access Management (IAM)

A practical learning and implementation project covering AWS Identity and Access Management (IAM), from fundamental concepts to advanced authorization and security architecture.

The project combines theoretical learning, hands-on Terraform implementations, AWS CLI validation, and technical publications.

## Project Objectives

- Understand AWS IAM architecture and core identity components.
- Design and evaluate IAM policies using the principle of least privilege.
- Implement IAM users, groups, roles, and permissions boundaries.
- Understand temporary credentials and role assumption.
- Configure IAM access for AWS workloads.
- Explore cross-account access and identity federation.
- Automate IAM infrastructure using Terraform.
- Apply IAM security best practices and troubleshooting techniques.

## Repository Structure

```javascript
AWS/
├── My_Study/
│   └── 1.IAM.md
│
└── IAM/
    ├── README.md
    │
    ├── terraform-labs/
    │   ├── 01-iam-users-groups/
    │   ├── 02-customer-managed-policy/
    │   ├── 03-ec2-iam-role/
    │   └── 04-permissions-boundary/
    │
    └── publication/
        └── linkedin/
            └── part-01-iam-fundamentals/
```

## Learning Guide

The complete study guide is maintained separately:

[AWS IAM — Complete Study Guide](../My_Study/1.IAM.md)

It covers IAM fundamentals, identities, policies, authorization, STS, cross-account access, federation, security, Terraform, troubleshooting, and architecture considerations.
## Terraform Hands-on Labs

![](Attachments/Screenshot%202026-12-13%20at%205.32.02%20PM.png)

| Lab | Topic                               | Status      |
| --- | ----------------------------------- | ----------- |
| 01  | IAM Users and Groups                | In progress |
| 02  | Customer-Managed IAM Policies       | In progress |
| 03  | EC2 IAM Roles and Instance Profiles | In progress |
| 04  | IAM Permissions Boundaries          | In progress |
Each lab will include its Terraform configuration, implementation notes, deployment instructions, validation commands, and cleanup instructions.


## Technical Stack

- **Cloud Provider:** Amazon Web Services (AWS)
- **Infrastructure as Code:** Terraform
- **CLI:** AWS CLI
- **Languages:** HCL, JSON, Bash
- **Version Control:** Git and GitHub

## Security Considerations

- Follow the principle of least privilege.
- Avoid committing credentials, access keys, or sensitive Terraform state.
- Prefer temporary credentials and IAM roles over long-term access keys.
- Review resource permissions before applying Terraform configurations.
- Clean up lab resources after completing experiments.

## Technical Publications

Technical articles and educational materials are published as part of the AWS IAM series.

- Part 01 — AWS IAM Fundamentals (Coming Soon)

## Disclaimer

This repository is intended for educational and portfolio purposes. Terraform configurations should be reviewed and adapted before being used in production environments.
