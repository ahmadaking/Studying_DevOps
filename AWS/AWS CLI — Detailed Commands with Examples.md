# AWS CLI — Detailed Commands with Examples

A practical companion for the **AWS Command Line Interface (v2)**. Every command includes a **detailed explanation**, a **realistic example**, and **notes / tips**.

> Replace placeholder values (IDs, bucket names, account numbers, regions) with your own. Output shown is trimmed and illustrative.

**General command pattern:**

```text
aws <service> <operation> [--parameters] [global options]
```

---

## Table of Contents

1. [Installation and Setup](#1-installation-and-setup)
2. [Configuration and Profiles](#2-configuration-and-profiles)
3. [Global Options, Output and Filtering](#3-global-options-output-and-filtering)
4. [STS — Who Am I?](#4-sts--who-am-i)
5. [IAM — Users, Roles, Policies](#5-iam--users-roles-policies)
6. [EC2 — Virtual Servers](#6-ec2--virtual-servers)
7. [VPC and Networking](#7-vpc-and-networking)
8. [S3 — Storage](#8-s3--storage)
9. [RDS — Databases](#9-rds--databases)
10. [Lambda — Serverless Functions](#10-lambda--serverless-functions)
11. [DynamoDB](#11-dynamodb)
12. [CloudFormation](#12-cloudformation)
13. [CloudWatch and Logs](#13-cloudwatch-and-logs)
14. [SNS and SQS](#14-sns-and-sqs)
15. [Route 53](#15-route-53)
16. [Systems Manager (SSM) and Secrets Manager](#16-systems-manager-ssm-and-secrets-manager)
17. [ECR, ECS and EKS](#17-ecr-ecs-and-eks)
18. [Cost Explorer](#18-cost-explorer)
19. [Scripting Tips, Waiters and Pagination](#19-scripting-tips-waiters-and-pagination)
20. [Troubleshooting and Best Practices](#20-troubleshooting-and-best-practices)

---

## 1. Installation and Setup

### aws --version

**Explanation:** Prints the installed AWS CLI version, Python runtime, and OS. Use it to confirm that the CLI is installed and that you are on **version 2** (recommended).

**Example:**

```bash
$ aws --version
aws-cli/2.15.10 Python/3.11.6 Linux/6.5.0 exe/x86_64.ubuntu.22
```

Installing on Linux (official installer):

```bash
curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"
unzip awscliv2.zip
sudo ./aws/install

# Update an existing installation
sudo ./aws/install --update
```

macOS / Windows:

```bash
brew install awscli                       # macOS (Homebrew)
winget install Amazon.AWSCLI              # Windows (winget)
```

**Notes / Tips:**

- Use AWS CLI **v2**; v1 is older and lacks features such as SSO login and auto-prompt.
- Enable interactive help/auto-complete: `aws --cli-auto-prompt` (or set `cli_auto_prompt = on` in the config).

---

### aws help

**Explanation:** Built-in documentation for any service or operation, right in the terminal, including all parameters and examples. Add `help` at any level.

**Example:**

```bash
aws help                              # list all services
aws ec2 help                          # list all EC2 operations
aws ec2 run-instances help            # full docs + examples for one operation
```

**Notes / Tips:**

- Press `q` to leave the help pager, and `/word` to search inside it.
- Always check the **EXAMPLES** section of `help` — it's the fastest way to learn the syntax.

---

## 2. Configuration and Profiles

### aws configure

**Explanation:** Interactively saves your **access key**, **secret key**, **default region**, and **default output format** to `~/.aws/credentials` and `~/.aws/config`. This is the first command to run after installation.

**Example:**

```bash
$ aws configure
AWS Access Key ID [None]: AKIAIOSFODNN7EXAMPLE
AWS Secret Access Key [None]: wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY
Default region name [None]: eu-west-1
Default output format [None]: json
```

**Notes / Tips:**

- Never share or commit your keys. Prefer **IAM Identity Center (SSO)** or IAM roles over long-lived access keys.
- Create a dedicated IAM user/role with least privilege rather than using the root account.

---

### aws configure --profile

**Explanation:** Manages **multiple named profiles** (for example `dev`, `prod`, or different accounts) so you can switch between accounts easily.

**Example:**

```bash
aws configure --profile dev
aws configure --profile prod

# Use a profile for one command
aws s3 ls --profile prod

# Use a profile for the whole terminal session
export AWS_PROFILE=dev
aws sts get-caller-identity
```

**Notes / Tips:**

- Profiles live in `~/.aws/config` (as `[profile dev]`) and `~/.aws/credentials` (as `[dev]`).
- Environment variables (`AWS_PROFILE`, `AWS_REGION`, `AWS_ACCESS_KEY_ID`, ...) override files; `--profile`/`--region` flags override environment variables.

---

### aws configure list / get / set

**Explanation:** Inspect where the CLI is taking its settings from, and read/write individual values without editing files by hand.

**Example:**

```bash
$ aws configure list
      Name                    Value             Type    Location
      ----                    -----             ----    --------
   profile                <not set>             None    None
access_key     ****************MPLE shared-credentials-file
secret_key     ****************EKEY shared-credentials-file
    region                eu-west-1      config-file    ~/.aws/config

aws configure get region
aws configure set region us-east-1
aws configure set output table --profile dev
```

**Notes / Tips:**

- `configure list` is the first thing to run when the CLI "uses the wrong account/region".

---

### aws configure sso / aws sso login

**Explanation:** Sets up and uses **IAM Identity Center (AWS SSO)**: you log in through the browser and the CLI gets **short-lived credentials** — no permanent access keys on disk.

**Example:**

```bash
# One-time setup of an SSO profile
aws configure sso
# SSO session name: my-sso
# SSO start URL: https://my-company.awsapps.com/start
# SSO region: eu-west-1
# ... choose account and role, give the profile a name (e.g. dev-admin)

# Daily login (opens the browser)
aws sso login --profile dev-admin

# Use it
aws s3 ls --profile dev-admin

# Log out
aws sso logout
```

**Notes / Tips:**

- When you see `The SSO session associated with this profile has expired`, simply run `aws sso login` again.

---

## 3. Global Options, Output and Filtering

### --region, --profile, --output

**Explanation:** Options available on **every** command: choose the region, the credentials profile, and the output format (`json`, `yaml`, `text`, `table`).

**Example:**

```bash
aws ec2 describe-instances --region us-east-1
aws ec2 describe-instances --profile prod --output table
aws ec2 describe-regions --output yaml
aws s3api list-buckets --output text
```

**Notes / Tips:**

- Most resources are **regional**: if a resource "disappears", check that you're in the right region. (IAM, Route 53, and CloudFront are global.)
- Disable the pager that opens for long output: `export AWS_PAGER=""` or use `--no-cli-pager`.

---

### --query (JMESPath)

**Explanation:** Filters and reshapes the JSON response on the **client side** using the JMESPath language, so you print only the fields you need instead of a wall of JSON.

**Example:**

```bash
# Only instance IDs
aws ec2 describe-instances \
  --query "Reservations[].Instances[].InstanceId" --output text

# Choose fields and rename them (table)
aws ec2 describe-instances \
  --query "Reservations[].Instances[].{ID:InstanceId,Type:InstanceType,State:State.Name,IP:PublicIpAddress}" \
  --output table

# Filter inside the query
aws ec2 describe-instances \
  --query "Reservations[].Instances[?State.Name=='running'].InstanceId" --output text

# Get the Name tag
aws ec2 describe-instances \
  --query "Reservations[].Instances[].Tags[?Key=='Name'].Value | []" --output text
```

**Notes / Tips:**

- Use **single quotes** around string literals inside the query and double quotes around the whole expression (or escape as needed on Windows).
- `--query` runs after the server returns everything. To limit what the **server** returns, use `--filters` (service-side filtering) where available.
- Combine with `jq` for advanced processing: `aws ... --output json | jq '.Reservations[].Instances[].InstanceId'`.

---

### --filters

**Explanation:** **Service-side** filtering supported by many `describe-*` calls — faster and cheaper than downloading everything and filtering locally.

**Example:**

```bash
aws ec2 describe-instances \
  --filters "Name=instance-state-name,Values=running" "Name=tag:Environment,Values=dev"
```

**Notes / Tips:**

- Filter names differ per service; see `aws ec2 describe-instances help` for the list.
- Multiple values for the same filter are OR-ed; multiple filters are AND-ed.

---

### --dry-run, --cli-input-json, --generate-cli-skeleton

**Explanation:**

- `--dry-run` (EC2 and some others) checks that you have **permission** and the request is valid, without performing it.
- `--generate-cli-skeleton` prints a JSON template of all parameters for a command; `--cli-input-json` / `--cli-input-yaml` runs a command from such a file. Great for complicated calls.

**Example:**

```bash
aws ec2 run-instances --image-id ami-0abc1234 --instance-type t3.micro --dry-run
# An error occurred (DryRunOperation) ... Request would have succeeded, but DryRun flag is set.

aws ec2 run-instances --generate-cli-skeleton > run.json
# edit run.json ...
aws ec2 run-instances --cli-input-json file://run.json
```

**Notes / Tips:**

- `DryRunOperation` error = **success** (you're allowed). `UnauthorizedOperation` means you lack permission.

---

## 4. STS — Who Am I?

### aws sts get-caller-identity

**Explanation:** Shows the **account ID, user/role ARN, and user ID** of the credentials the CLI is currently using. It needs no special permissions, which makes it the best "am I logged in as the right identity?" check.

**Example:**

```bash
$ aws sts get-caller-identity
{
    "UserId": "AIDAEXAMPLEUSERID",
    "Account": "123456789012",
    "Arn": "arn:aws:iam::123456789012:user/ahmed"
}

# Only the account ID (useful in scripts)
ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)
```

**Notes / Tips:**

- Run it before any `delete`/`terminate`/`destroy` operation to be sure you're in the right account.

---

### aws sts assume-role

**Explanation:** Requests **temporary credentials** for another IAM role (cross-account access, privileged roles, etc.).

**Example:**

```bash
aws sts assume-role \
  --role-arn arn:aws:iam::222222222222:role/AdminRole \
  --role-session-name my-session \
  --query "Credentials.[AccessKeyId,SecretAccessKey,SessionToken]" --output text

# Export them
export AWS_ACCESS_KEY_ID=...
export AWS_SECRET_ACCESS_KEY=...
export AWS_SESSION_TOKEN=...
```

**Notes / Tips:**

- Easier alternative: define the role in `~/.aws/config` with `role_arn` and `source_profile`, then just use `--profile`.
- Temporary credentials expire (default 1 hour).

---

## 5. IAM — Users, Roles, Policies

### aws iam create-user / list-users / delete-user

**Explanation:** Create, list, and remove IAM users.

**Example:**

```bash
aws iam create-user --user-name sara
aws iam list-users --query "Users[].UserName" --output table
aws iam get-user --user-name sara
aws iam delete-user --user-name sara       # must remove keys, policies, groups first
```

**Notes / Tips:**

- For humans prefer **IAM Identity Center**; IAM users are best for specific legacy/service use cases.

---

### aws iam create-access-key

**Explanation:** Generates an **access key pair** for a user. The secret is shown **only once**.

**Example:**

```bash
$ aws iam create-access-key --user-name sara
{
    "AccessKey": {
        "UserName": "sara",
        "AccessKeyId": "AKIAEXAMPLE",
        "Status": "Active",
        "SecretAccessKey": "wJalr...EXAMPLEKEY"
    }
}

aws iam list-access-keys --user-name sara
aws iam update-access-key --user-name sara --access-key-id AKIAEXAMPLE --status Inactive
aws iam delete-access-key --user-name sara --access-key-id AKIAEXAMPLE
```

**Notes / Tips:**

- Rotate keys regularly and deactivate before deleting to check nothing breaks.
- A user can have at most 2 access keys.

---

### aws iam attach-user-policy / list-attached-user-policies

**Explanation:** Attaches a managed policy (AWS-managed or your own) to a user.

**Example:**

```bash
aws iam attach-user-policy \
  --user-name sara \
  --policy-arn arn:aws:iam::aws:policy/AmazonS3ReadOnlyAccess

aws iam list-attached-user-policies --user-name sara
aws iam detach-user-policy --user-name sara \
  --policy-arn arn:aws:iam::aws:policy/AmazonS3ReadOnlyAccess
```

**Notes / Tips:**

- Better practice: attach policies to **groups** or **roles**, not individual users.

---

### aws iam create-policy

**Explanation:** Creates a **custom managed policy** from a JSON document.

**Example:**

```bash
# s3-read-policy.json
cat > s3-read-policy.json <<'EOF'
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": ["s3:GetObject", "s3:ListBucket"],
      "Resource": [
        "arn:aws:s3:::my-app-bucket",
        "arn:aws:s3:::my-app-bucket/*"
      ]
    }
  ]
}
EOF

aws iam create-policy \
  --policy-name MyAppS3Read \
  --policy-document file://s3-read-policy.json
```

**Notes / Tips:**

- `file://` reads the JSON from a file; `fileb://` is used for binary files.
- Follow **least privilege**: only the actions and resources really needed.

---

### aws iam create-role / attach-role-policy

**Explanation:** Creates a role that a service (e.g. EC2, Lambda) or another account can assume. A role needs a **trust policy** (who can assume it) and **permission policies** (what it can do).

**Example:**

```bash
# trust-ec2.json
cat > trust-ec2.json <<'EOF'
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Principal": { "Service": "ec2.amazonaws.com" },
    "Action": "sts:AssumeRole"
  }]
}
EOF

aws iam create-role --role-name app-ec2-role \
  --assume-role-policy-document file://trust-ec2.json

aws iam attach-role-policy --role-name app-ec2-role \
  --policy-arn arn:aws:iam::123456789012:policy/MyAppS3Read

# EC2 needs an instance profile to use the role
aws iam create-instance-profile --instance-profile-name app-ec2-profile
aws iam add-role-to-instance-profile \
  --instance-profile-name app-ec2-profile --role-name app-ec2-role
```

**Notes / Tips:**

- Console creates the instance profile automatically; the CLI/Terraform do not.
- Role changes can take a few seconds to propagate.

---

### aws iam list-roles / get-role / list-policies

**Explanation:** Explore existing roles and policies.

**Example:**

```bash
aws iam list-roles --query "Roles[].RoleName" --output table
aws iam get-role --role-name app-ec2-role
aws iam list-attached-role-policies --role-name app-ec2-role
aws iam list-policies --scope Local          # only your own custom policies
aws iam get-account-summary
```

---

## 6. EC2 — Virtual Servers

### aws ec2 describe-instances

**Explanation:** Lists your EC2 instances with all their details (state, IPs, tags, AMI, security groups...). The raw output is huge, so combine it with `--query` or `--filters`.

**Example:**

```bash
# Readable table of all instances
aws ec2 describe-instances \
  --query "Reservations[].Instances[].{Name:Tags[?Key=='Name']|[0].Value,ID:InstanceId,Type:InstanceType,State:State.Name,PublicIP:PublicIpAddress}" \
  --output table

-------------------------------------------------------------------
|                        DescribeInstances                        |
+----------------------+-------------+--------------+-------------+
|          ID          |    Name     |  PublicIP    |    State    |
+----------------------+-------------+--------------+-------------+
|  i-0abc123def4567890 |  web-server |  54.171.10.25|  running    |
+----------------------+-------------+--------------+-------------+

# Only running instances in a region
aws ec2 describe-instances --region us-east-1 \
  --filters "Name=instance-state-name,Values=running" \
  --query "Reservations[].Instances[].InstanceId" --output text
```

**Notes / Tips:**

- Results are grouped in **Reservations**, hence the `Reservations[].Instances[]` path.
- Stopped instances have no public IP unless an Elastic IP is attached.

---

### aws ec2 run-instances

**Explanation:** Launches one or more new EC2 instances.

**Example:**

```bash
# Find the latest Amazon Linux 2023 AMI via the public SSM parameter
AMI_ID=$(aws ssm get-parameter \
  --name /aws/service/ami-amazon-linux-latest/al2023-ami-kernel-default-x86_64 \
  --query Parameter.Value --output text)

aws ec2 run-instances \
  --image-id "$AMI_ID" \
  --instance-type t3.micro \
  --key-name my-key \
  --security-group-ids sg-0123456789abcdef0 \
  --subnet-id subnet-0123456789abcdef0 \
  --count 1 \
  --tag-specifications 'ResourceType=instance,Tags=[{Key=Name,Value=web-server},{Key=Environment,Value=dev}]' \
  --user-data file://init.sh \
  --metadata-options HttpTokens=required \
  --query "Instances[0].InstanceId" --output text
# i-0abc123def4567890
```

**Notes / Tips:**

- Test permissions first with `--dry-run`.
- `--user-data file://init.sh` runs a script on first boot (the CLI base64-encodes it for you).
- `--iam-instance-profile Name=app-ec2-profile` attaches a role.

---

### aws ec2 start-instances / stop-instances / reboot-instances / terminate-instances

**Explanation:** Control the instance lifecycle. **Stop** keeps the instance and its disks (you pay only for storage); **terminate** deletes it permanently.

**Example:**

```bash
aws ec2 stop-instances      --instance-ids i-0abc123def4567890
aws ec2 start-instances     --instance-ids i-0abc123def4567890
aws ec2 reboot-instances    --instance-ids i-0abc123def4567890
aws ec2 terminate-instances --instance-ids i-0abc123def4567890

# Wait until it's really running
aws ec2 wait instance-running --instance-ids i-0abc123def4567890
```

**Notes / Tips:**

- Termination is **irreversible**. Enable protection with `aws ec2 modify-instance-attribute --instance-id i-... --disable-api-termination`.
- A stopped instance's public IP changes after restart (unless it has an Elastic IP).

---

### aws ec2 create-key-pair

**Explanation:** Creates an SSH key pair. AWS stores the public key; you receive the private key **once**.

**Example:**

```bash
aws ec2 create-key-pair --key-name my-key \
  --query KeyMaterial --output text > my-key.pem
chmod 400 my-key.pem

ssh -i my-key.pem ec2-user@54.171.10.25

aws ec2 describe-key-pairs
aws ec2 delete-key-pair --key-name my-key
```

**Notes / Tips:**

- Default SSH users: `ec2-user` (Amazon Linux), `ubuntu` (Ubuntu), `admin` (Debian).
- You can import your own public key with `aws ec2 import-key-pair --key-name my-key --public-key-material fileb://~/.ssh/id_ed25519.pub`.

---

### aws ec2 create-security-group / authorize-security-group-ingress

**Explanation:** Creates a firewall (security group) and opens ports in it.

**Example:**

```bash
SG_ID=$(aws ec2 create-security-group \
  --group-name web-sg \
  --description "Web server SG" \
  --vpc-id vpc-0123456789abcdef0 \
  --query GroupId --output text)

# SSH only from your IP
MY_IP=$(curl -s https://checkip.amazonaws.com)
aws ec2 authorize-security-group-ingress \
  --group-id "$SG_ID" --protocol tcp --port 22 --cidr ${MY_IP}/32

# HTTP/HTTPS from anywhere
aws ec2 authorize-security-group-ingress \
  --group-id "$SG_ID" --protocol tcp --port 80  --cidr 0.0.0.0/0
aws ec2 authorize-security-group-ingress \
  --group-id "$SG_ID" --protocol tcp --port 443 --cidr 0.0.0.0/0

aws ec2 describe-security-groups --group-ids "$SG_ID"
aws ec2 revoke-security-group-ingress \
  --group-id "$SG_ID" --protocol tcp --port 80 --cidr 0.0.0.0/0
aws ec2 delete-security-group --group-id "$SG_ID"
```

**Notes / Tips:**

- Security groups are **stateful** and allow-only; outbound traffic is allowed by default.
- Never open SSH (22) or RDP (3389) to `0.0.0.0/0` outside of a throw-away test.

---

### aws ec2 describe-images

**Explanation:** Searches for AMIs (machine images). Always set `--owners` — otherwise the search is enormous.

**Example:**

```bash
aws ec2 describe-images --owners amazon \
  --filters "Name=name,Values=al2023-ami-2023*" "Name=architecture,Values=x86_64" \
  --query "sort_by(Images,&CreationDate)[-1].{ID:ImageId,Name:Name,Date:CreationDate}"
```

**Notes / Tips:**

- `sort_by(...)[-1]` returns the newest image.
- AMI IDs differ per region.

---

### aws ec2 volumes and snapshots

**Explanation:** Manage EBS disks and back them up with snapshots.

**Example:**

```bash
aws ec2 describe-volumes --query "Volumes[].{ID:VolumeId,Size:Size,State:State}" --output table

aws ec2 create-volume --availability-zone eu-west-1a --size 20 --volume-type gp3
aws ec2 attach-volume --volume-id vol-0abc --instance-id i-0abc --device /dev/sdf

aws ec2 create-snapshot --volume-id vol-0abc --description "Before upgrade"
aws ec2 describe-snapshots --owner-ids self
aws ec2 delete-snapshot --snapshot-id snap-0abc
```

**Notes / Tips:**

- After attaching a volume you must still format and mount it inside the OS.
- Unused volumes and old snapshots keep costing money — clean them up.

---

### aws ec2 allocate-address / associate-address

**Explanation:** Allocates a static public IPv4 (Elastic IP) and attaches it to an instance.

**Example:**

```bash
aws ec2 allocate-address --domain vpc
aws ec2 associate-address --instance-id i-0abc --allocation-id eipalloc-0abc
aws ec2 disassociate-address --association-id eipassoc-0abc
aws ec2 release-address --allocation-id eipalloc-0abc
```

**Notes / Tips:**

- Public IPv4 addresses are billed; release Elastic IPs you no longer need.

---

### aws ec2 describe-regions / describe-availability-zones

**Explanation:** Lists the regions enabled for your account and the AZs of the current region.

**Example:**

```bash
aws ec2 describe-regions --query "Regions[].RegionName" --output text
aws ec2 describe-availability-zones --region eu-west-1 \
  --query "AvailabilityZones[].ZoneName" --output text
```

---

## 7. VPC and Networking

### aws ec2 create-vpc / create-subnet / internet gateway

**Explanation:** Builds a custom network step by step: VPC → subnet → internet gateway → route table.

**Example:**

```bash
# 1) VPC
VPC_ID=$(aws ec2 create-vpc --cidr-block 10.0.0.0/16 \
  --tag-specifications 'ResourceType=vpc,Tags=[{Key=Name,Value=my-vpc}]' \
  --query Vpc.VpcId --output text)
aws ec2 modify-vpc-attribute --vpc-id "$VPC_ID" --enable-dns-hostnames

# 2) Public subnet
SUBNET_ID=$(aws ec2 create-subnet --vpc-id "$VPC_ID" \
  --cidr-block 10.0.1.0/24 --availability-zone eu-west-1a \
  --query Subnet.SubnetId --output text)
aws ec2 modify-subnet-attribute --subnet-id "$SUBNET_ID" --map-public-ip-on-launch

# 3) Internet gateway
IGW_ID=$(aws ec2 create-internet-gateway --query InternetGateway.InternetGatewayId --output text)
aws ec2 attach-internet-gateway --internet-gateway-id "$IGW_ID" --vpc-id "$VPC_ID"

# 4) Route table with a default route to the IGW
RT_ID=$(aws ec2 create-route-table --vpc-id "$VPC_ID" --query RouteTable.RouteTableId --output text)
aws ec2 create-route --route-table-id "$RT_ID" \
  --destination-cidr-block 0.0.0.0/0 --gateway-id "$IGW_ID"
aws ec2 associate-route-table --route-table-id "$RT_ID" --subnet-id "$SUBNET_ID"
```

**Notes / Tips:**

- A subnet is "public" only because its route table has a route to an Internet Gateway.
- Deleting a VPC requires removing its dependencies first (instances, NAT gateways, IGW, subnets, route tables, security groups).

---

### aws ec2 describe-vpcs / describe-subnets

**Explanation:** Inspect existing networking.

**Example:**

```bash
aws ec2 describe-vpcs --query "Vpcs[].{ID:VpcId,CIDR:CidrBlock,Default:IsDefault}" --output table
aws ec2 describe-subnets --filters "Name=vpc-id,Values=$VPC_ID" \
  --query "Subnets[].{ID:SubnetId,AZ:AvailabilityZone,CIDR:CidrBlock}" --output table
aws ec2 describe-route-tables --filters "Name=vpc-id,Values=$VPC_ID"
aws ec2 describe-nat-gateways
```

---

## 8. S3 — Storage

> S3 has **two command sets**: `aws s3` (high-level, friendly: `ls`, `cp`, `sync`) and `aws s3api` (low-level, one command per API call).

### aws s3 mb / ls / rb

**Explanation:** Make, list, and remove buckets. Bucket names are **globally unique**.

**Example:**

```bash
aws s3 mb s3://my-unique-bucket-123456 --region eu-west-1
aws s3 ls                                    # list all buckets
aws s3 ls s3://my-unique-bucket-123456       # list objects in a bucket
aws s3 ls s3://my-unique-bucket-123456/logs/ --recursive --human-readable --summarize
aws s3 rb s3://my-unique-bucket-123456            # only if empty
aws s3 rb s3://my-unique-bucket-123456 --force    # deletes ALL objects, then the bucket
```

**Notes / Tips:**

- `--force` is destructive; double-check the bucket name.

---

### aws s3 cp

**Explanation:** Copies files between local ↔ S3 or S3 ↔ S3.

**Example:**

```bash
aws s3 cp report.pdf s3://my-bucket/reports/                  # upload
aws s3 cp s3://my-bucket/reports/report.pdf ./downloads/      # download
aws s3 cp s3://my-bucket/a.txt s3://other-bucket/a.txt         # bucket to bucket

# A whole folder
aws s3 cp ./site s3://my-bucket/site/ --recursive

# Only some files
aws s3 cp ./logs s3://my-bucket/logs/ --recursive \
  --exclude "*" --include "*.log"

# Storage class and encryption
aws s3 cp backup.tar.gz s3://my-bucket/ --storage-class STANDARD_IA --sse AES256

# From/to stdin and stdout
echo "hello" | aws s3 cp - s3://my-bucket/hello.txt
aws s3 cp s3://my-bucket/hello.txt -
```

**Notes / Tips:**

- Large files are automatically uploaded in multipart mode.
- Add `--dryrun` to preview what would be copied.

---

### aws s3 sync

**Explanation:** Synchronizes a directory with a bucket (or two buckets), copying only **new or changed** files. Perfect for backups and static website deployments.

**Example:**

```bash
aws s3 sync ./build s3://my-bucket/website/
aws s3 sync s3://my-bucket/website/ ./backup/                # download
aws s3 sync ./build s3://my-bucket/website/ --delete          # also remove files deleted locally
aws s3 sync ./build s3://my-bucket/website/ --dryrun          # preview only
aws s3 sync ./build s3://my-bucket/website/ --exclude ".git/*" --exclude "*.tmp"
```

**Notes / Tips:**

- `--delete` can wipe remote files — run with `--dryrun` first.
- Sync compares size and modified time by default.

---

### aws s3 mv / rm

**Explanation:** Move (rename) or delete objects.

**Example:**

```bash
aws s3 mv s3://my-bucket/old-name.txt s3://my-bucket/new-name.txt
aws s3 rm s3://my-bucket/file.txt
aws s3 rm s3://my-bucket/logs/ --recursive                    # delete a "folder"
aws s3 rm s3://my-bucket/ --recursive --exclude "*" --include "*.tmp"
```

**Notes / Tips:**

- In a versioned bucket, `rm` only adds a **delete marker**; older versions remain (and cost money).

---

### aws s3 presign

**Explanation:** Creates a **temporary signed URL** so anyone can download a private object without AWS credentials.

**Example:**

```bash
aws s3 presign s3://my-bucket/reports/report.pdf --expires-in 3600
# https://my-bucket.s3.amazonaws.com/reports/report.pdf?X-Amz-Algorithm=...
```

**Notes / Tips:**

- The URL stops working after `--expires-in` seconds (default 3600).
- It grants only the permissions that the signing identity has.

---

### aws s3api — bucket configuration

**Explanation:** The low-level commands cover settings the high-level `aws s3` commands can't: versioning, policies, encryption, public access, lifecycle, and more.

**Example:**

```bash
# Create a bucket outside us-east-1 (LocationConstraint is required)
aws s3api create-bucket --bucket my-bucket-123456 --region eu-west-1 \
  --create-bucket-configuration LocationConstraint=eu-west-1

# Versioning
aws s3api put-bucket-versioning --bucket my-bucket-123456 \
  --versioning-configuration Status=Enabled

# Block all public access
aws s3api put-public-access-block --bucket my-bucket-123456 \
  --public-access-block-configuration \
  BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true

# Default encryption
aws s3api put-bucket-encryption --bucket my-bucket-123456 \
  --server-side-encryption-configuration \
  '{"Rules":[{"ApplyServerSideEncryptionByDefault":{"SSEAlgorithm":"AES256"}}]}'

# Bucket policy from a file
aws s3api put-bucket-policy --bucket my-bucket-123456 --policy file://policy.json

# Inspect
aws s3api get-bucket-versioning --bucket my-bucket-123456
aws s3api list-object-versions --bucket my-bucket-123456
aws s3api list-objects-v2 --bucket my-bucket-123456 --prefix logs/ \
  --query "Contents[].{Key:Key,Size:Size}" --output table
aws s3api head-object --bucket my-bucket-123456 --key logs/app.log
```

**Notes / Tips:**

- For `us-east-1` omit `--create-bucket-configuration`.
- Enable **Block Public Access** on every bucket unless you intentionally host public content.

---

### aws s3 website hosting

**Explanation:** Quick static website hosting from a bucket.

**Example:**

```bash
aws s3 website s3://my-bucket-123456/ --index-document index.html --error-document error.html
aws s3 sync ./site s3://my-bucket-123456/
# Public access must be explicitly allowed (public-access-block + bucket policy).
# For production, prefer CloudFront + Origin Access Control instead.
```

---

## 9. RDS — Databases

### aws rds describe-db-instances

**Explanation:** Lists your database instances and their status/endpoint.

**Example:**

```bash
aws rds describe-db-instances \
  --query "DBInstances[].{ID:DBInstanceIdentifier,Engine:Engine,Class:DBInstanceClass,Status:DBInstanceStatus,Endpoint:Endpoint.Address}" \
  --output table
```

---

### aws rds create-db-instance

**Explanation:** Creates a managed database instance.

**Example:**

```bash
aws rds create-db-instance \
  --db-instance-identifier app-db \
  --engine postgres \
  --db-instance-class db.t3.micro \
  --allocated-storage 20 \
  --master-username dbadmin \
  --manage-master-user-password \
  --db-name appdb \
  --vpc-security-group-ids sg-0123456789abcdef0 \
  --db-subnet-group-name my-db-subnet-group \
  --no-publicly-accessible \
  --storage-encrypted \
  --backup-retention-period 7

aws rds wait db-instance-available --db-instance-identifier app-db
```

**Notes / Tips:**

- `--manage-master-user-password` lets AWS store and rotate the password in Secrets Manager (instead of `--master-user-password`).
- Creation takes several minutes — use the `wait` command in scripts.

---

### aws rds stop / start / reboot / snapshot / delete

**Explanation:** Day-2 operations on a database.

**Example:**

```bash
aws rds stop-db-instance   --db-instance-identifier app-db      # stops for up to 7 days
aws rds start-db-instance  --db-instance-identifier app-db
aws rds reboot-db-instance --db-instance-identifier app-db

aws rds create-db-snapshot --db-instance-identifier app-db --db-snapshot-identifier app-db-before-upgrade
aws rds describe-db-snapshots --db-instance-identifier app-db

# Delete (dev): skip final snapshot
aws rds delete-db-instance --db-instance-identifier app-db --skip-final-snapshot
# Delete (prod): keep a final snapshot
aws rds delete-db-instance --db-instance-identifier app-db \
  --final-db-snapshot-identifier app-db-final
```

**Notes / Tips:**

- A stopped RDS instance is automatically started again after 7 days.
- Deleting with `--skip-final-snapshot` loses the data permanently.

---

## 10. Lambda — Serverless Functions

### aws lambda create-function

**Explanation:** Creates a function from a ZIP file with its code and an IAM execution role.

**Example:**

```bash
# handler.py
cat > handler.py <<'EOF'
def handler(event, context):
    return {"statusCode": 200, "body": "Hello from Lambda!"}
EOF
zip function.zip handler.py

aws lambda create-function \
  --function-name hello \
  --runtime python3.12 \
  --role arn:aws:iam::123456789012:role/lambda-exec-role \
  --handler handler.handler \
  --zip-file fileb://function.zip \
  --timeout 10 \
  --memory-size 128
```

**Notes / Tips:**

- The `--handler` format is `<file name>.<function name>`.
- The role must trust `lambda.amazonaws.com` and normally has `AWSLambdaBasicExecutionRole` (for CloudWatch Logs).
- Check the currently supported runtimes in the Lambda documentation.

---

### aws lambda invoke

**Explanation:** Runs a function synchronously and saves the response to a file.

**Example:**

```bash
aws lambda invoke \
  --function-name hello \
  --payload '{"name":"Ahmed"}' \
  --cli-binary-format raw-in-base64-out \
  response.json

cat response.json
# {"statusCode": 200, "body": "Hello from Lambda!"}
```

**Notes / Tips:**

- In CLI v2 you need `--cli-binary-format raw-in-base64-out` to pass plain JSON in `--payload`.
- Use `--invocation-type Event` for asynchronous invocation.

---

### aws lambda update-function-code / update-function-configuration

**Explanation:** Deploy new code or change settings like environment variables, memory, and timeout.

**Example:**

```bash
zip function.zip handler.py
aws lambda update-function-code --function-name hello --zip-file fileb://function.zip

aws lambda update-function-configuration --function-name hello \
  --environment "Variables={ENVIRONMENT=prod,LOG_LEVEL=info}" \
  --memory-size 256 --timeout 30

aws lambda list-functions --query "Functions[].{Name:FunctionName,Runtime:Runtime}" --output table
aws lambda get-function --function-name hello
aws lambda delete-function --function-name hello
```

**Notes / Tips:**

- Wait for an update to finish before the next one: `aws lambda wait function-updated --function-name hello`.

---

## 11. DynamoDB

### aws dynamodb create-table

**Explanation:** Creates a NoSQL table. Only key attributes are declared up front.

**Example:**

```bash
aws dynamodb create-table \
  --table-name orders \
  --attribute-definitions AttributeName=customer_id,AttributeType=S AttributeName=order_id,AttributeType=S \
  --key-schema AttributeName=customer_id,KeyType=HASH AttributeName=order_id,KeyType=RANGE \
  --billing-mode PAY_PER_REQUEST

aws dynamodb wait table-exists --table-name orders
aws dynamodb list-tables
aws dynamodb describe-table --table-name orders
```

---

### aws dynamodb put-item / get-item / query / scan / delete-item

**Explanation:** Work with items. Values must include the data type: `S` (string), `N` (number), `BOOL`, `L`, `M`, ...

**Example:**

```bash
# Write
aws dynamodb put-item --table-name orders --item '{
  "customer_id": {"S": "c-100"},
  "order_id":    {"S": "o-1"},
  "total":       {"N": "49.99"},
  "status":      {"S": "NEW"}
}'

# Read one item by key
aws dynamodb get-item --table-name orders \
  --key '{"customer_id":{"S":"c-100"},"order_id":{"S":"o-1"}}'

# Query: all orders of a customer (efficient, uses the key)
aws dynamodb query --table-name orders \
  --key-condition-expression "customer_id = :c" \
  --expression-attribute-values '{":c":{"S":"c-100"}}'

# Scan: reads the whole table (slow/expensive on big tables)
aws dynamodb scan --table-name orders \
  --filter-expression "#s = :st" \
  --expression-attribute-names '{"#s":"status"}' \
  --expression-attribute-values '{":st":{"S":"NEW"}}'

# Update and delete
aws dynamodb update-item --table-name orders \
  --key '{"customer_id":{"S":"c-100"},"order_id":{"S":"o-1"}}' \
  --update-expression "SET #s = :v" \
  --expression-attribute-names '{"#s":"status"}' \
  --expression-attribute-values '{":v":{"S":"SHIPPED"}}'

aws dynamodb delete-item --table-name orders \
  --key '{"customer_id":{"S":"c-100"},"order_id":{"S":"o-1"}}'
aws dynamodb delete-table --table-name orders
```

**Notes / Tips:**

- `status` is a reserved word in DynamoDB, so it must be aliased with `--expression-attribute-names`.
- Prefer `query` over `scan` whenever possible.
- For JSON input from a file use `--item file://item.json`.

---

## 12. CloudFormation

### aws cloudformation deploy

**Explanation:** The easiest way to create **or update** a stack from a template: it creates a change set, executes it, and waits for the result.

**Example:**

```bash
# template.yaml
cat > template.yaml <<'EOF'
AWSTemplateFormatVersion: '2010-09-09'
Resources:
  MyBucket:
    Type: AWS::S3::Bucket
Outputs:
  BucketName:
    Value: !Ref MyBucket
EOF

aws cloudformation validate-template --template-body file://template.yaml

aws cloudformation deploy \
  --template-file template.yaml \
  --stack-name my-stack \
  --parameter-overrides Environment=dev \
  --capabilities CAPABILITY_IAM CAPABILITY_NAMED_IAM \
  --tags Project=demo
```

**Notes / Tips:**

- `--capabilities CAPABILITY_IAM` is mandatory when the template creates IAM resources.
- `deploy` returns an error "No changes to deploy" when nothing changed — that's normal (add `--no-fail-on-empty-changeset` for scripts).

---

### aws cloudformation describe-stacks / events / delete-stack

**Explanation:** Inspect stack status and outputs, debug failures, and clean up.

**Example:**

```bash
aws cloudformation describe-stacks --stack-name my-stack \
  --query "Stacks[0].{Status:StackStatus,Outputs:Outputs}"

aws cloudformation describe-stack-events --stack-name my-stack \
  --query "StackEvents[?ResourceStatus=='CREATE_FAILED'].[LogicalResourceId,ResourceStatusReason]" --output table

aws cloudformation list-stack-resources --stack-name my-stack
aws cloudformation list-stacks --stack-status-filter CREATE_COMPLETE UPDATE_COMPLETE

aws cloudformation delete-stack --stack-name my-stack
aws cloudformation wait stack-delete-complete --stack-name my-stack
```

**Notes / Tips:**

- On failure, `describe-stack-events` shows the exact reason (`ResourceStatusReason`).

---

## 13. CloudWatch and Logs

### aws logs tail

**Explanation:** Streams log events from a log group in real time (like `tail -f`).

**Example:**

```bash
aws logs describe-log-groups --query "logGroups[].logGroupName" --output text

aws logs tail /aws/lambda/hello --follow
aws logs tail /aws/lambda/hello --since 1h
aws logs tail /aws/lambda/hello --since 30m --filter-pattern "ERROR"
```

**Notes / Tips:**

- Time units for `--since`: `s`, `m`, `h`, `d`, `w` (e.g. `15m`, `2d`).

---

### aws logs filter-log-events / create-log-group

**Explanation:** Search logs for a pattern, and manage log groups and retention.

**Example:**

```bash
aws logs filter-log-events \
  --log-group-name /aws/lambda/hello \
  --filter-pattern "ERROR" \
  --start-time $(date -d '1 hour ago' +%s)000

aws logs create-log-group --log-group-name /my-app/prod
aws logs put-retention-policy --log-group-name /my-app/prod --retention-in-days 14
aws logs delete-log-group --log-group-name /my-app/prod
```

**Notes / Tips:**

- Log groups keep logs **forever** by default — set a retention period to control costs.
- `--start-time` is in milliseconds (hence the `000` appended to the seconds value).

---

### aws cloudwatch get-metric-statistics / put-metric-alarm

**Explanation:** Read metrics and create alarms.

**Example:**

```bash
# Average CPU of an instance over the last hour (5-minute periods)
aws cloudwatch get-metric-statistics \
  --namespace AWS/EC2 --metric-name CPUUtilization \
  --dimensions Name=InstanceId,Value=i-0abc123def4567890 \
  --start-time $(date -u -d '1 hour ago' +%Y-%m-%dT%H:%M:%SZ) \
  --end-time $(date -u +%Y-%m-%dT%H:%M:%SZ) \
  --period 300 --statistics Average

# Alarm: CPU > 80% for 10 minutes, notify an SNS topic
aws cloudwatch put-metric-alarm \
  --alarm-name web-high-cpu \
  --namespace AWS/EC2 --metric-name CPUUtilization \
  --dimensions Name=InstanceId,Value=i-0abc123def4567890 \
  --statistic Average --period 300 --evaluation-periods 2 \
  --threshold 80 --comparison-operator GreaterThanThreshold \
  --alarm-actions arn:aws:sns:eu-west-1:123456789012:ops-alerts

aws cloudwatch describe-alarms --state-value ALARM
aws cloudwatch delete-alarms --alarm-names web-high-cpu
```

**Notes / Tips:**

- The `date -d` syntax above is for GNU/Linux; on macOS use `date -u -v-1H ...`.

---

## 14. SNS and SQS

### aws sns create-topic / subscribe / publish

**Explanation:** SNS is a pub/sub notification service: create a topic, subscribe endpoints (email, SMS, SQS, Lambda), and publish messages.

**Example:**

```bash
TOPIC_ARN=$(aws sns create-topic --name ops-alerts --query TopicArn --output text)

aws sns subscribe --topic-arn "$TOPIC_ARN" --protocol email --notification-endpoint you@example.com
# Confirm the subscription from the email AWS sends you

aws sns publish --topic-arn "$TOPIC_ARN" \
  --subject "Deploy finished" --message "Version 1.2.3 is live"

aws sns list-subscriptions-by-topic --topic-arn "$TOPIC_ARN"
aws sns delete-topic --topic-arn "$TOPIC_ARN"
```

---

### aws sqs create-queue / send-message / receive-message

**Explanation:** SQS is a message queue. Producers send messages; consumers receive and delete them after processing.

**Example:**

```bash
QUEUE_URL=$(aws sqs create-queue --queue-name jobs --query QueueUrl --output text)

aws sqs send-message --queue-url "$QUEUE_URL" --message-body '{"job":"resize","id":42}'

aws sqs receive-message --queue-url "$QUEUE_URL" --max-number-of-messages 1 --wait-time-seconds 10
# take the "ReceiptHandle" from the response
aws sqs delete-message --queue-url "$QUEUE_URL" --receipt-handle "<ReceiptHandle>"

aws sqs get-queue-attributes --queue-url "$QUEUE_URL" --attribute-names ApproximateNumberOfMessages
aws sqs purge-queue  --queue-url "$QUEUE_URL"      # delete ALL messages
aws sqs delete-queue --queue-url "$QUEUE_URL"
```

**Notes / Tips:**

- If you don't delete a message after processing, it reappears after the _visibility timeout_.
- `--wait-time-seconds` enables long polling and reduces cost.

---

## 15. Route 53

### aws route53 list-hosted-zones / change-resource-record-sets

**Explanation:** Manage DNS zones and records. Record changes are described in a JSON "change batch".

**Example:**

```bash
aws route53 list-hosted-zones --query "HostedZones[].{Name:Name,ID:Id}" --output table
aws route53 list-resource-record-sets --hosted-zone-id Z0123456789ABC

# Create or update an A record
cat > change.json <<'EOF'
{
  "Changes": [{
    "Action": "UPSERT",
    "ResourceRecordSet": {
      "Name": "app.example.com",
      "Type": "A",
      "TTL": 300,
      "ResourceRecords": [{ "Value": "54.171.10.25" }]
    }
  }]
}
EOF

aws route53 change-resource-record-sets \
  --hosted-zone-id Z0123456789ABC --change-batch file://change.json
```

**Notes / Tips:**

- `UPSERT` creates the record if it doesn't exist and updates it if it does.
- Route 53 is a **global** service, so no region is needed.

---

## 16. Systems Manager (SSM) and Secrets Manager

### aws ssm get-parameter / put-parameter

**Explanation:** Parameter Store keeps configuration values and secrets (encrypted as `SecureString`).

**Example:**

```bash
aws ssm put-parameter --name /myapp/prod/db_host --value "db.example.internal" --type String
aws ssm put-parameter --name /myapp/prod/api_key --value "s3cr3t" --type SecureString

aws ssm get-parameter --name /myapp/prod/db_host --query Parameter.Value --output text
aws ssm get-parameter --name /myapp/prod/api_key --with-decryption --query Parameter.Value --output text
aws ssm get-parameters-by-path --path /myapp/prod --recursive --with-decryption
aws ssm delete-parameter --name /myapp/prod/api_key
```

**Notes / Tips:**

- Use hierarchical names (`/app/env/key`) so you can fetch a whole group at once.
- Public parameters exist too, e.g. the latest Amazon Linux AMI ID.

---

### aws ssm start-session / send-command

**Explanation:** Connect to an instance **without SSH keys or open ports** (Session Manager) or run commands on many instances at once. Requires the SSM agent, an instance profile with `AmazonSSMManagedInstanceCore`, and (for `start-session`) the Session Manager plugin installed locally.

**Example:**

```bash
aws ssm start-session --target i-0abc123def4567890

aws ssm send-command \
  --document-name "AWS-RunShellScript" \
  --targets "Key=tag:Environment,Values=dev" \
  --parameters 'commands=["uptime","df -h"]'

aws ssm describe-instance-information --query "InstanceInformationList[].InstanceId"
```

**Notes / Tips:**

- If an instance doesn't appear in `describe-instance-information`, check its IAM role and its network path to the SSM endpoints.

---

### aws secretsmanager create-secret / get-secret-value

**Explanation:** Stores secrets with encryption, versioning, and optional automatic rotation.

**Example:**

```bash
aws secretsmanager create-secret --name prod/db/credentials \
  --secret-string '{"username":"dbadmin","password":"S0meSecret!"}'

aws secretsmanager get-secret-value --secret-id prod/db/credentials \
  --query SecretString --output text

aws secretsmanager update-secret --secret-id prod/db/credentials \
  --secret-string '{"username":"dbadmin","password":"N3wSecret!"}'

aws secretsmanager delete-secret --secret-id prod/db/credentials \
  --recovery-window-in-days 7
```

**Notes / Tips:**

- Avoid typing secrets directly in commands (shell history!); read them from a file or a prompt instead.
- Secrets Manager costs more than Parameter Store but offers built-in rotation.

---

## 17. ECR, ECS and EKS

### aws ecr — push a Docker image

**Explanation:** ECR is AWS's private container registry. You authenticate Docker with a temporary token, then tag and push.

**Example:**

```bash
ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)
REGION=eu-west-1
REPO=my-app

aws ecr create-repository --repository-name $REPO --image-scanning-configuration scanOnPush=true

aws ecr get-login-password --region $REGION \
  | docker login --username AWS --password-stdin $ACCOUNT_ID.dkr.ecr.$REGION.amazonaws.com

docker build -t $REPO .
docker tag  $REPO:latest $ACCOUNT_ID.dkr.ecr.$REGION.amazonaws.com/$REPO:latest
docker push $ACCOUNT_ID.dkr.ecr.$REGION.amazonaws.com/$REPO:latest

aws ecr list-images --repository-name $REPO
aws ecr delete-repository --repository-name $REPO --force
```

**Notes / Tips:**

- The login token is valid for 12 hours.

---

### aws ecs list-clusters / list-services / update-service

**Explanation:** Inspect and control ECS containers.

**Example:**

```bash
aws ecs list-clusters
aws ecs list-services --cluster my-cluster
aws ecs describe-services --cluster my-cluster --services my-service \
  --query "services[].{Name:serviceName,Running:runningCount,Desired:desiredCount}"

# Scale
aws ecs update-service --cluster my-cluster --service my-service --desired-count 3

# Redeploy with the latest image
aws ecs update-service --cluster my-cluster --service my-service --force-new-deployment
```

---

### aws eks update-kubeconfig

**Explanation:** Adds an EKS cluster to your local `~/.kube/config` so `kubectl` can talk to it.

**Example:**

```bash
aws eks list-clusters
aws eks update-kubeconfig --name my-cluster --region eu-west-1
kubectl get nodes
```

**Notes / Tips:**

- You need both the AWS permission to call EKS and Kubernetes RBAC access (via EKS access entries or the `aws-auth` ConfigMap).

---

## 18. Cost Explorer

### aws ce get-cost-and-usage

**Explanation:** Retrieves your spending, grouped by service, tag, or account — useful to catch forgotten resources.

**Example:**

```bash
aws ce get-cost-and-usage \
  --time-period Start=2026-12-01,End=2026-12-08 \
  --granularity DAILY \
  --metrics UnblendedCost \
  --group-by Type=DIMENSION,Key=SERVICE \
  --query "ResultsByTime[].Groups[].{Service:Keys[0],Cost:Metrics.UnblendedCost.Amount}" \
  --output table
```

**Notes / Tips:**

- Cost Explorer is a global endpoint in `us-east-1`; each API request costs a small fee.
- Set up **AWS Budgets** alerts too: `aws budgets create-budget ...` (or use the console).

---

## 19. Scripting Tips, Waiters and Pagination

### Waiters (`aws <service> wait ...`)

**Explanation:** Block until a resource reaches a certain state — better than `sleep`.

**Example:**

```bash
aws ec2 wait instance-running --instance-ids i-0abc
aws ec2 wait instance-status-ok --instance-ids i-0abc
aws rds wait db-instance-available --db-instance-identifier app-db
aws cloudformation wait stack-create-complete --stack-name my-stack
aws s3api wait bucket-exists --bucket my-bucket
```

---

### Pagination (`--max-items`, `--page-size`, `--no-paginate`)

**Explanation:** The CLI automatically fetches **all pages** of results for list operations. You can control that behavior.

**Example:**

```bash
aws s3api list-objects-v2 --bucket big-bucket --max-items 100
aws s3api list-objects-v2 --bucket big-bucket --page-size 500     # fewer API calls per page
aws iam list-users --no-paginate                                   # only the first page
```

---

### Handy script patterns

```bash
# Stop all running instances tagged Environment=dev
IDS=$(aws ec2 describe-instances \
  --filters "Name=tag:Environment,Values=dev" "Name=instance-state-name,Values=running" \
  --query "Reservations[].Instances[].InstanceId" --output text)
[ -n "$IDS" ] && aws ec2 stop-instances --instance-ids $IDS

# Loop over all regions
for r in $(aws ec2 describe-regions --query "Regions[].RegionName" --output text); do
  echo "== $r =="
  aws ec2 describe-instances --region "$r" \
    --query "Reservations[].Instances[].InstanceId" --output text
done

# Find unattached EBS volumes (wasting money)
aws ec2 describe-volumes --filters Name=status,Values=available \
  --query "Volumes[].{ID:VolumeId,Size:Size}" --output table

# Delete all objects older than ... → use S3 lifecycle rules instead of scripts
```

**Notes / Tips:**

- Use `--output text` + `--query` for values you assign to shell variables.
- Always quote variables (`"$VAR"`) and use `set -euo pipefail` in bash scripts.

---

## 20. Troubleshooting and Best Practices

### Common errors

|Error|Likely cause|Fix|
|---|---|---|
|`Unable to locate credentials`|No credentials configured|`aws configure` / `aws sso login` / set `AWS_PROFILE`|
|`The security token included in the request is invalid / expired`|Expired temporary credentials|Log in again or refresh the session|
|`AccessDenied` / `UnauthorizedOperation`|IAM user/role lacks permission|Check policies, SCPs, permission boundaries; use `--debug`|
|`InvalidClientTokenId`|Wrong/inactive access key|Verify with `aws sts get-caller-identity`|
|`Could not connect to the endpoint URL`|Wrong region or no internet/proxy|Add `--region`; check network|
|`BucketAlreadyExists`|S3 names are global|Choose a more unique name|
|`RequestLimitExceeded` / throttling|Too many API calls|Retry with backoff; `export AWS_MAX_ATTEMPTS=10`|
|`An error occurred (DryRunOperation)`|`--dry-run` used and allowed|Not an error — remove `--dry-run` to run for real|

### Debugging commands

```bash
aws sts get-caller-identity               # who am I?
aws configure list                        # where do settings come from?
aws <command> --debug 2>debug.log         # full HTTP-level debugging
aws <command> --generate-cli-skeleton     # see all parameters
```

### Best practices

|Area|Recommendation|
|---|---|
|Credentials|Use SSO/IAM roles with short-lived credentials; never commit keys; rotate old keys|
|Safety|Check `aws sts get-caller-identity` and `--region` before destructive commands; use `--dry-run` / `--dryrun` first|
|Least privilege|Grant only the permissions a person/script needs|
|Automation|Use `--query` + `--output text/json`, waiters, and `set -euo pipefail`; consider Terraform/CloudFormation for repeatable infrastructure|
|Cost|Clean up test resources (instances, NAT gateways, EIPs, volumes, snapshots, RDS); set up Budgets alerts|
|Productivity|`aws --cli-auto-prompt`, shell aliases, and `aws <service> help` for examples|

**Useful aliases:**

```bash
alias awswho='aws sts get-caller-identity'
alias ec2ls='aws ec2 describe-instances --query "Reservations[].Instances[].{ID:InstanceId,Name:Tags[?Key==\`Name\`]|[0].Value,State:State.Name,IP:PublicIpAddress}" --output table'
```

> **Reminder:** Check the [AWS CLI Command Reference](https://docs.aws.amazon.com/cli/latest/reference/) for the exact parameters of your CLI version — services regularly add options and deprecate old ones.