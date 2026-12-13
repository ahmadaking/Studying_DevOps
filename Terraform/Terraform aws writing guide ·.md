# Writing Terraform Files for AWS — Detailed Guide with Examples

A practical guide to **writing Terraform code (HCL) for AWS**. Every topic includes a **detailed explanation**, a **realistic example**, and **notes / tips**.

> Tested against: Terraform **1.x** and the **AWS provider 5.x / 6.x**. Resource arguments change between provider versions, so always cross-check the [AWS provider docs](https://registry.terraform.io/providers/hashicorp/aws/latest/docs).

---

## Table of Contents

1. [Project Structure and File Naming](#1-project-structure-and-file-naming)
2. [The `terraform` Block](#2-the-terraform-block)
3. [The `provider` Block](#3-the-provider-block)
4. [Resources](#4-resources)
5. [Data Sources](#5-data-sources)
6. [Input Variables](#6-input-variables)
7. [Locals](#7-locals)
8. [Outputs](#8-outputs)
9. [Meta-Arguments](#9-meta-arguments)
    - [count](#count) · [for_each](#for_each) · [depends_on](#depends_on) · [lifecycle](#lifecycle) · [provider alias](#provider-alias-multi-region)
10. [Expressions and Functions](#10-expressions-and-functions)
    - [Conditionals](#conditionals) · [for expressions](#for-expressions) · [dynamic blocks](#dynamic-blocks) · [Useful functions](#useful-functions)
11. [Modules](#11-modules)
12. [Remote State (S3 Backend)](#12-remote-state-s3-backend)
13. [AWS Examples — Building Real Infrastructure](#13-aws-examples--building-real-infrastructure)
    - [13.1 EC2 + Security Group + Elastic IP](#131-ec2--security-group--elastic-ip)
    - [13.2 S3 Bucket (secure)](#132-s3-bucket-secure)
    - [13.3 IAM Role, Policy and Instance Profile](#133-iam-role-policy-and-instance-profile)
    - [13.4 VPC (subnets, IGW, NAT, routes)](#134-vpc-subnets-igw-nat-routes)
    - [13.5 Application Load Balancer + Auto Scaling](#135-application-load-balancer--auto-scaling)
    - [13.6 RDS Database](#136-rds-database)
    - [13.7 Lambda Function](#137-lambda-function)
    - [13.8 DynamoDB Table](#138-dynamodb-table)
    - [13.9 CloudWatch Alarm + SNS](#139-cloudwatch-alarm--sns)
14. [Refactoring: moved and import blocks](#14-refactoring-moved-and-import-blocks)
15. [Validation: preconditions and checks](#15-validation-preconditions-and-checks)
16. [Best Practices and Security](#16-best-practices-and-security)

---

## 1. Project Structure and File Naming

**Explanation:** Terraform reads **every `.tf` file in the current directory** and merges them into one configuration. File names are only a convention for humans, but a consistent layout makes projects much easier to maintain.

**Example (small project):**

```text
my-aws-project/
├── versions.tf        # terraform {} block, required providers
├── providers.tf       # provider "aws" {}
├── variables.tf       # input variables
├── locals.tf          # local values
├── main.tf            # main resources (or split: network.tf, compute.tf, ...)
├── data.tf            # data sources
├── outputs.tf         # outputs
├── terraform.tfvars   # variable values (do not commit secrets)
├── .terraform.lock.hcl  # provider lock file (COMMIT this)
└── .gitignore
```

**Example (multiple environments with modules):**

```text
infra/
├── modules/
│   ├── vpc/
│   │   ├── main.tf
│   │   ├── variables.tf
│   │   └── outputs.tf
│   └── ec2/
│       ├── main.tf
│       ├── variables.tf
│       └── outputs.tf
└── environments/
    ├── dev/
    │   ├── main.tf
    │   └── dev.tfvars
    └── prod/
        ├── main.tf
        └── prod.tfvars
```

**Notes / Tips:**

- Never commit `.terraform/`, `*.tfstate`, `*.tfstate.backup`, or secret `*.tfvars` files.
- Do commit `.terraform.lock.hcl` so every teammate and CI run uses identical provider versions.
- Start with a single `main.tf`; split into more files only when it gets long.

---

## 2. The `terraform` Block

**Explanation:** Configures Terraform itself: the minimum **Terraform version**, the **providers** you need (and their versions), and optionally the **backend** where state is stored.

**Example:**

```hcl
# versions.tf
terraform {
  required_version = ">= 1.6.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
    random = {
      source  = "hashicorp/random"
      version = "~> 3.5"
    }
  }
}
```

**Version constraint operators:**

|Constraint|Meaning|
|---|---|
|`= 5.31.0`|Exactly this version|
|`>= 5.0`|This version or newer|
|`~> 5.0`|Any `5.x` (>= 5.0, < 6.0)|
|`~> 5.31.0`|Any `5.31.x` (>= 5.31.0, < 5.32.0)|
|`>= 5.0, < 5.40`|A range|

**Notes / Tips:**

- Use `~>` for providers: you get bug fixes but avoid surprise breaking changes from a new major version.
- After changing versions run `terraform init -upgrade`.

---

## 3. The `provider` Block

**Explanation:** Tells Terraform how to talk to AWS: which **region**, which **credentials/profile**, and optional settings such as `default_tags` that are applied automatically to every taggable resource.

**Example:**

```hcl
# providers.tf
provider "aws" {
  region  = "eu-west-1"
  profile = "my-profile"          # optional: a profile from ~/.aws/credentials

  default_tags {
    tags = {
      Project     = "my-app"
      Environment = "dev"
      ManagedBy   = "terraform"
    }
  }
}
```

**How Terraform finds AWS credentials (in order):**

1. Credentials set inside the provider block _(avoid this!)_
2. Environment variables: `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_SESSION_TOKEN`, `AWS_PROFILE`, `AWS_REGION`
3. Shared credentials / config files (`~/.aws/credentials`, created by `aws configure`)
4. IAM role of the machine (EC2 instance profile, ECS task role, etc.)

```bash
# Recommended for local work
aws configure
# or
export AWS_PROFILE=my-profile
export AWS_REGION=eu-west-1
```

Assuming a role:

```hcl
provider "aws" {
  region = "eu-west-1"

  assume_role {
    role_arn = "arn:aws:iam::123456789012:role/terraform-deployer"
  }
}
```

**Notes / Tips:**

- **Never hard-code** `access_key` / `secret_key` in `.tf` files — they end up in Git and in the state file.
- `default_tags` saves you from repeating `tags = {...}` on every resource (resource-level tags are merged and override defaults).
- In CI/CD prefer OIDC / IAM roles over long-lived access keys.

---

## 4. Resources

**Explanation:** A `resource` block declares a piece of infrastructure Terraform must create and manage. Syntax:

```text
resource "<PROVIDER_TYPE>" "<LOCAL_NAME>" {
  argument = value
}
```

The **type** (e.g. `aws_instance`) comes from the provider; the **local name** (e.g. `web`) is your own identifier. Together they form the address `aws_instance.web`.

**Example:**

```hcl
resource "aws_instance" "web" {
  ami           = "ami-0c55b159cbfafe1f0"
  instance_type = "t3.micro"

  tags = {
    Name = "web-server"
  }
}

# Reference another resource's attribute: <type>.<name>.<attribute>
resource "aws_eip" "web_ip" {
  instance = aws_instance.web.id      # implicit dependency
  domain   = "vpc"
}
```

**Arguments vs attributes:**

- **Arguments** are what _you_ set (`ami`, `instance_type`).
- **Attributes** are what you _read_ — some are set by you, others are computed by AWS after creation (`id`, `arn`, `public_ip`).

**Notes / Tips:**

- Referencing `aws_instance.web.id` creates an **implicit dependency**: Terraform automatically creates the instance before the EIP.
- Each resource's documentation page lists _Argument Reference_, _Attribute Reference_, and an **Import** section.
- Use descriptive local names (`web`, `db`, `public_a`), not `this1` / `test`.

---

## 5. Data Sources

**Explanation:** A `data` block **reads existing information** instead of creating something. Typical uses: find the latest AMI, get the current AWS account ID, list availability zones, or look up a resource created elsewhere.

**Example:**

```hcl
# Latest Amazon Linux 2023 AMI
data "aws_ami" "al2023" {
  most_recent = true
  owners      = ["amazon"]

  filter {
    name   = "name"
    values = ["al2023-ami-2023.*-x86_64"]
  }

  filter {
    name   = "virtualization-type"
    values = ["hvm"]
  }
}

# Availability zones in the current region
data "aws_availability_zones" "available" {
  state = "available"
}

# Who am I? / Which region?
data "aws_caller_identity" "current" {}
data "aws_region" "current" {}

# Look up an existing VPC by tag
data "aws_vpc" "shared" {
  tags = {
    Name = "shared-vpc"
  }
}

resource "aws_instance" "web" {
  ami           = data.aws_ami.al2023.id          # data.<type>.<name>.<attr>
  instance_type = "t3.micro"
}

output "account_id" {
  value = data.aws_caller_identity.current.account_id
}
```

**Notes / Tips:**

- Data sources are prefixed with `data.` when referenced.
- Using `data.aws_ami` avoids hard-coding AMI IDs, which differ per region and become outdated.
- If a data source finds zero or multiple matches (where one is expected), the plan fails — tighten your filters.

---

## 6. Input Variables

**Explanation:** Variables make your code **reusable and configurable**. Declare them in `variables.tf`, use them as `var.<name>`, and provide values via defaults, `.tfvars` files, `-var`, or `TF_VAR_` environment variables.

**Example:**

```hcl
# variables.tf
variable "environment" {
  description = "Deployment environment"
  type        = string
  default     = "dev"

  validation {
    condition     = contains(["dev", "staging", "prod"], var.environment)
    error_message = "environment must be dev, staging, or prod."
  }
}

variable "instance_type" {
  description = "EC2 instance size"
  type        = string
  default     = "t3.micro"
}

variable "instance_count" {
  type    = number
  default = 2
}

variable "enable_monitoring" {
  type    = bool
  default = false
}

variable "availability_zones" {
  type    = list(string)
  default = ["eu-west-1a", "eu-west-1b"]
}

variable "extra_tags" {
  type    = map(string)
  default = {}
}

variable "db_config" {
  type = object({
    engine         = string
    instance_class = string
    storage_gb     = number
  })
  default = {
    engine         = "postgres"
    instance_class = "db.t3.micro"
    storage_gb     = 20
  }
}

variable "db_password" {
  type      = string
  sensitive = true          # hidden in plan/apply output
}
```

```hcl
# Using them
resource "aws_instance" "web" {
  ami           = data.aws_ami.al2023.id
  instance_type = var.instance_type
  monitoring    = var.enable_monitoring
}
```

```hcl
# terraform.tfvars  (auto-loaded)  or  prod.tfvars (use -var-file)
environment    = "prod"
instance_type  = "t3.large"
instance_count = 3
extra_tags = {
  Owner = "platform-team"
}
```

```bash
terraform apply -var-file=prod.tfvars
terraform apply -var="instance_type=t3.small"
export TF_VAR_db_password='S0meSecret!'    # best way for secrets locally
```

**Value precedence (low → high):** 
default → `TF_VAR_*` env → `terraform.tfvars` → `*.auto.tfvars` → `-var` / `-var-file`.

**Notes / Tips:**

- Always add `description` and `type`.
- `sensitive = true` hides the value in CLI output, but it is **still stored in plain text in the state file** — protect your state.
- Use `validation` blocks to fail early with a friendly error message.

---

## 7. Locals

**Explanation:** `locals` are named expressions computed inside the module — like constants/temporary variables. They remove repetition and give complex expressions a readable name. They cannot be set from outside.

**Example:**

```hcl
locals {
  name_prefix = "${var.project}-${var.environment}"

  common_tags = merge(
    {
      Project     = var.project
      Environment = var.environment
    },
    var.extra_tags
  )

  is_prod = var.environment == "prod"
}

resource "aws_s3_bucket" "logs" {
  bucket = "${local.name_prefix}-logs"
  tags   = local.common_tags
}
```

**Notes / Tips:**

- Singular `local.` when you _use_ it, plural `locals {}` when you _declare_ it.
- Don't overuse locals; a value used once is usually clearer inline.

---

## 8. Outputs

**Explanation:** Outputs **print useful values** after `apply` (IPs, URLs, ARNs) and expose values from a **module** to its caller. They can also be read by other Terraform projects via remote state.

**Example:**

```hcl
# outputs.tf
output "web_public_ip" {
  description = "Public IP of the web server"
  value       = aws_instance.web.public_ip
}

output "web_url" {
  value = "http://${aws_instance.web.public_dns}"
}

output "all_instance_ids" {
  value = aws_instance.fleet[*].id           # splat expression
}

output "db_endpoint" {
  value     = aws_db_instance.main.endpoint
  sensitive = true                            # hidden unless requested by name
}
```

```bash
terraform output
terraform output -raw web_public_ip
terraform output -json
```

**Notes / Tips:**

- Use `-raw` in shell scripts: `ssh ec2-user@$(terraform output -raw web_public_ip)`.
- Mark outputs derived from sensitive variables as `sensitive = true`, or Terraform will refuse to apply.

---

## 9. Meta-Arguments

Meta-arguments work on **any** resource and change how Terraform treats it.

### count

**Explanation:** Creates **N copies** of a resource. Use `count.index` to tell them apart (starts at 0).

**Example:**

```hcl
resource "aws_instance" "fleet" {
  count         = 3
  ami           = data.aws_ami.al2023.id
  instance_type = "t3.micro"

  tags = {
    Name = "server-${count.index + 1}"       # server-1, server-2, server-3
  }
}

# Reference: aws_instance.fleet[0].id   or   aws_instance.fleet[*].id

# Common pattern: create a resource conditionally
resource "aws_eip" "web" {
  count    = var.assign_eip ? 1 : 0
  instance = aws_instance.web.id
  domain   = "vpc"
}
```

**Notes / Tips:**

- Items are tracked **by index**. Removing the _first_ item of a list-based `count` shifts every index and may destroy/re-create resources. Prefer `for_each` for collections.
- `count = condition ? 1 : 0` is the standard "optional resource" trick.

---

### for_each

**Explanation:** Creates one resource **per item** of a map or set, tracked by a **stable key** — safer than `count` for real-world collections.

**Example:**

```hcl
# Over a map
variable "buckets" {
  type = map(object({ versioning = bool }))
  default = {
    logs    = { versioning = false }
    backups = { versioning = true }
  }
}

resource "aws_s3_bucket" "this" {
  for_each = var.buckets
  bucket   = "mycompany-${each.key}-${var.environment}"
}

resource "aws_s3_bucket_versioning" "this" {
  for_each = { for k, v in var.buckets : k => v if v.versioning }
  bucket   = aws_s3_bucket.this[each.key].id

  versioning_configuration {
    status = "Enabled"
  }
}

# Over a set of strings
resource "aws_iam_user" "devs" {
  for_each = toset(["ali", "sara", "omar"])
  name     = each.value                       # for sets: each.key == each.value
}
```

**Notes / Tips:**

- Reference with the key: `aws_s3_bucket.this["logs"].arn`.
- The keys must be known at **plan time** (can't depend on values only known after apply).
- Use `toset()` to convert a list to a set.

---

### depends_on

**Explanation:** Declares an **explicit dependency** when Terraform can't see one from references (for example, hidden IAM permissions).

**Example:**

```hcl
resource "aws_instance" "app" {
  ami           = data.aws_ami.al2023.id
  instance_type = "t3.micro"

  depends_on = [aws_iam_role_policy_attachment.app_s3]
}
```

**Notes / Tips:** Use it sparingly. Normal references already create dependencies; overusing `depends_on` slows plans and hides intent.

---

### lifecycle

**Explanation:** Customizes how Terraform creates, updates, and destroys a resource.

**Example:**

```hcl
resource "aws_instance" "web" {
  ami           = data.aws_ami.al2023.id
  instance_type = "t3.micro"

  lifecycle {
    create_before_destroy = true          # create the replacement first (less downtime)
    prevent_destroy       = true          # error if a plan would destroy it
    ignore_changes        = [tags, ami]   # don't react to changes made outside Terraform
    replace_triggered_by  = [aws_security_group.web.id]   # force re-create when this changes
  }
}
```

**Notes / Tips:**

- Put `prevent_destroy = true` on databases, state buckets, and other precious resources.
- `ignore_changes = [desired_capacity]` is very common for Auto Scaling groups managed by scaling policies.

---

### provider alias (multi-region)

**Explanation:** Lets you configure the **same provider more than once** (for example, two regions or two accounts) and choose which one a resource uses.

**Example:**

```hcl
provider "aws" {
  region = "eu-west-1"
}

provider "aws" {
  alias  = "virginia"
  region = "us-east-1"
}

# Uses the default provider (eu-west-1)
resource "aws_s3_bucket" "eu" {
  bucket = "my-app-eu-bucket"
}

# Uses the aliased provider (us-east-1)
resource "aws_acm_certificate" "cloudfront_cert" {
  provider          = aws.virginia            # CloudFront certs must live in us-east-1
  domain_name       = "example.com"
  validation_method = "DNS"
}
```

---

## 10. Expressions and Functions

### Conditionals

```hcl
# condition ? value_if_true : value_if_false
instance_type = var.environment == "prod" ? "m5.large" : "t3.micro"

multi_az = local.is_prod
```

### for expressions

**Explanation:** Transform lists and maps into new lists/maps (like list comprehensions).

```hcl
locals {
  names = ["web", "api", "worker"]

  # list → list
  upper_names = [for n in local.names : upper(n)]           # ["WEB","API","WORKER"]

  # list → map
  name_map = { for n in local.names : n => "${n}-${var.environment}" }

  # filter
  prod_only = [for s in var.servers : s.name if s.env == "prod"]
}
```

### dynamic blocks

**Explanation:** Generates **repeated nested blocks** (like several `ingress` rules) from a collection, instead of copy-pasting.

```hcl
variable "ingress_ports" {
  type    = list(number)
  default = [22, 80, 443]
}

resource "aws_security_group" "web" {
  name   = "web-sg"
  vpc_id = aws_vpc.main.id

  dynamic "ingress" {
    for_each = var.ingress_ports
    content {
      from_port   = ingress.value
      to_port     = ingress.value
      protocol    = "tcp"
      cidr_blocks = ["0.0.0.0/0"]
      description = "Allow port ${ingress.value}"
    }
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}
```

**Notes / Tips:** The iterator name defaults to the block name (`ingress`). Don't use `dynamic` when you only have 1–2 static blocks — plain blocks are easier to read.

### Useful functions

Test any of these quickly with `terraform console`.

|Function|Example|Result|
|---|---|---|
|`format`|`format("web-%02d", 3)`|`"web-03"`|
|`join` / `split`|`join(",", ["a","b"])`|`"a,b"`|
|`lower` / `upper`|`lower("ABC")`|`"abc"`|
|`merge`|`merge({a=1},{b=2})`|`{a=1, b=2}`|
|`lookup`|`lookup(var.sizes, "dev", "t3.micro")`|value or default|
|`element`|`element(var.azs, 1)`|second item|
|`length`|`length(var.azs)`|`2`|
|`cidrsubnet`|`cidrsubnet("10.0.0.0/16", 8, 1)`|`"10.0.1.0/24"`|
|`file`|`file("${path.module}/user_data.sh")`|file contents|
|`templatefile`|`templatefile("init.tpl", { name = "app" })`|rendered text|
|`jsonencode`|`jsonencode({a = 1})`|`"{\"a\":1}"`|
|`toset` / `tolist`|`toset(["a","a"])`|`["a"]`|
|`try`|`try(var.x.y, "default")`|fallback on error|

Useful built-in references: `path.module`, `path.root`, `terraform.workspace`.

---

## 11. Modules

**Explanation:** A module is a **folder of Terraform files used as a reusable building block**. The directory you run Terraform in is the _root module_; it calls _child modules_ with `module` blocks and passes inputs. You can use your own local modules or ready-made ones from the Terraform Registry.

**Example — a local module:**

```hcl
# modules/ec2/variables.tf
variable "name"          { type = string }
variable "instance_type" { type = string, default = "t3.micro" }
variable "subnet_id"     { type = string }
variable "sg_ids"        { type = list(string) }
```

```hcl
# modules/ec2/main.tf
data "aws_ami" "al2023" {
  most_recent = true
  owners      = ["amazon"]
  filter {
    name   = "name"
    values = ["al2023-ami-2023.*-x86_64"]
  }
}

resource "aws_instance" "this" {
  ami                    = data.aws_ami.al2023.id
  instance_type          = var.instance_type
  subnet_id              = var.subnet_id
  vpc_security_group_ids = var.sg_ids
  tags                   = { Name = var.name }
}
```

```hcl
# modules/ec2/outputs.tf
output "instance_id" { value = aws_instance.this.id }
output "private_ip"  { value = aws_instance.this.private_ip }
```

```hcl
# root main.tf — calling the module
module "web" {
  source        = "./modules/ec2"
  name          = "web-1"
  instance_type = "t3.small"
  subnet_id     = aws_subnet.public_a.id
  sg_ids        = [aws_security_group.web.id]
}

output "web_ip" {
  value = module.web.private_ip         # module.<name>.<output>
}
```

**Example — a registry module (official VPC module):**

```hcl
module "vpc" {
  source  = "terraform-aws-modules/vpc/aws"
  version = "~> 5.0"

  name = "my-vpc"
  cidr = "10.0.0.0/16"

  azs             = ["eu-west-1a", "eu-west-1b"]
  public_subnets  = ["10.0.1.0/24", "10.0.2.0/24"]
  private_subnets = ["10.0.11.0/24", "10.0.12.0/24"]

  enable_nat_gateway = true
  single_nat_gateway = true            # cheaper for dev
}
```

**Notes / Tips:**

- Run `terraform init` (or `terraform get`) after adding or changing a module `source`.
- Always pin registry modules with `version`.
- Learn by writing a few simple modules yourself before relying heavily on big community ones — you'll understand what they create.

---

## 12. Remote State (S3 Backend)

**Explanation:** By default state is a local `terraform.tfstate`. For teamwork and safety, store it **remotely in S3** (versioned and encrypted) with **state locking** so two people can't apply at the same time.

**Step 1 — create the bucket (once, separately or manually):**

```hcl
resource "aws_s3_bucket" "tf_state" {
  bucket = "mycompany-terraform-state-123456789012"

  lifecycle {
    prevent_destroy = true
  }
}

resource "aws_s3_bucket_versioning" "tf_state" {
  bucket = aws_s3_bucket.tf_state.id
  versioning_configuration {
    status = "Enabled"
  }
}

resource "aws_s3_bucket_server_side_encryption_configuration" "tf_state" {
  bucket = aws_s3_bucket.tf_state.id
  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = "AES256"
    }
  }
}

resource "aws_s3_bucket_public_access_block" "tf_state" {
  bucket                  = aws_s3_bucket.tf_state.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}
```

**Step 2 — configure the backend:**

```hcl
terraform {
  backend "s3" {
    bucket       = "mycompany-terraform-state-123456789012"
    key          = "dev/network/terraform.tfstate"
    region       = "eu-west-1"
    encrypt      = true
    use_lockfile = true          # native S3 locking (Terraform 1.10+)
  }
}
```

For older Terraform versions (or if you prefer it), locking uses a DynamoDB table:

```hcl
resource "aws_dynamodb_table" "tf_lock" {
  name         = "terraform-locks"
  billing_mode = "PAY_PER_REQUEST"
  hash_key     = "LockID"

  attribute {
    name = "LockID"
    type = "S"
  }
}

# and in the backend block:  dynamodb_table = "terraform-locks"
```

```bash
terraform init -migrate-state     # move local state into S3
```

**Reading another project's state:**

```hcl
data "terraform_remote_state" "network" {
  backend = "s3"
  config = {
    bucket = "mycompany-terraform-state-123456789012"
    key    = "dev/network/terraform.tfstate"
    region = "eu-west-1"
  }
}

# use: data.terraform_remote_state.network.outputs.vpc_id
```

**Notes / Tips:**

- Backend blocks **cannot use variables** — values must be literals (or passed with `-backend-config`).
- Use a different `key` for each project/environment.
- Check the current docs: the DynamoDB-based locking approach is being phased out in favor of `use_lockfile`.

---

## 13. AWS Examples — Building Real Infrastructure

> **Cost warning:** NAT Gateways, ALBs, and RDS cost money even when idle. Use the Free Tier where possible and run `terraform destroy` after practicing.

### 13.1 EC2 + Security Group + Elastic IP

**Explanation:** The classic first project: a web server in the default VPC with SSH/HTTP access and a fixed public IP, bootstrapped by a `user_data` script.

**Example:**

```hcl
data "aws_vpc" "default" {
  default = true
}

data "aws_ami" "al2023" {
  most_recent = true
  owners      = ["amazon"]
  filter {
    name   = "name"
    values = ["al2023-ami-2023.*-x86_64"]
  }
}

resource "aws_security_group" "web" {
  name        = "web-sg"
  description = "Allow SSH and HTTP"
  vpc_id      = data.aws_vpc.default.id
}

resource "aws_vpc_security_group_ingress_rule" "http" {
  security_group_id = aws_security_group.web.id
  cidr_ipv4         = "0.0.0.0/0"
  from_port         = 80
  to_port           = 80
  ip_protocol       = "tcp"
}

resource "aws_vpc_security_group_ingress_rule" "ssh" {
  security_group_id = aws_security_group.web.id
  cidr_ipv4         = var.my_ip_cidr            # e.g. "41.33.10.5/32"
  from_port         = 22
  to_port           = 22
  ip_protocol       = "tcp"
}

resource "aws_vpc_security_group_egress_rule" "all_out" {
  security_group_id = aws_security_group.web.id
  cidr_ipv4         = "0.0.0.0/0"
  ip_protocol       = "-1"
}

resource "aws_key_pair" "deployer" {
  key_name   = "deployer-key"
  public_key = file("~/.ssh/id_ed25519.pub")
}

resource "aws_instance" "web" {
  ami                    = data.aws_ami.al2023.id
  instance_type          = "t3.micro"
  key_name               = aws_key_pair.deployer.key_name
  vpc_security_group_ids = [aws_security_group.web.id]

  user_data = <<-EOF
    #!/bin/bash
    dnf install -y nginx
    systemctl enable --now nginx
    echo "<h1>Hello from Terraform</h1>" > /usr/share/nginx/html/index.html
  EOF

  user_data_replace_on_change = true

  root_block_device {
    volume_size = 20
    volume_type = "gp3"
    encrypted   = true
  }

  metadata_options {
    http_tokens = "required"                 # enforce IMDSv2
  }

  tags = {
    Name = "web-server"
  }
}

resource "aws_eip" "web" {
  instance = aws_instance.web.id
  domain   = "vpc"
}

output "web_url" {
  value = "http://${aws_eip.web.public_ip}"
}
```

**Notes / Tips:**

- The `<<-EOF` heredoc (with the dash) strips leading indentation.
- For longer scripts keep them in a file: `user_data = file("${path.module}/scripts/init.sh")` or `templatefile(...)`.
- Restrict SSH to **your IP**, never `0.0.0.0/0` in real environments (or skip SSH entirely and use AWS Systems Manager Session Manager).

---

### 13.2 S3 Bucket (secure)

**Explanation:** Since AWS provider v4, bucket settings (versioning, encryption, lifecycle…) are **separate resources** attached to `aws_s3_bucket` instead of arguments inside it.

**Example:**

```hcl
resource "aws_s3_bucket" "assets" {
  bucket = "mycompany-assets-${var.environment}"
}

resource "aws_s3_bucket_versioning" "assets" {
  bucket = aws_s3_bucket.assets.id
  versioning_configuration {
    status = "Enabled"
  }
}

resource "aws_s3_bucket_server_side_encryption_configuration" "assets" {
  bucket = aws_s3_bucket.assets.id
  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = "AES256"
    }
  }
}

resource "aws_s3_bucket_public_access_block" "assets" {
  bucket                  = aws_s3_bucket.assets.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

resource "aws_s3_bucket_lifecycle_configuration" "assets" {
  bucket = aws_s3_bucket.assets.id

  rule {
    id     = "expire-old-logs"
    status = "Enabled"

    filter {
      prefix = "logs/"
    }

    transition {
      days          = 30
      storage_class = "STANDARD_IA"
    }

    expiration {
      days = 365
    }
  }
}

# Upload a file as an object
resource "aws_s3_object" "index" {
  bucket       = aws_s3_bucket.assets.id
  key          = "index.html"
  source       = "${path.module}/files/index.html"
  etag         = filemd5("${path.module}/files/index.html")   # re-upload when content changes
  content_type = "text/html"
}
```

**Notes / Tips:**

- Bucket names are **globally unique** across all of AWS — add your company/account/env to the name.
- A bucket that still contains objects can't be deleted; add `force_destroy = true` to the bucket **only for throw-away environments**.

---

### 13.3 IAM Role, Policy and Instance Profile

**Explanation:** Give an EC2 instance permissions (e.g., read an S3 bucket) **without access keys** by attaching an IAM role through an instance profile. Using `aws_iam_policy_document` data sources gives validated, readable policies.

**Example:**

```hcl
# 1) Trust policy: who may assume the role (EC2 service)
data "aws_iam_policy_document" "ec2_assume" {
  statement {
    actions = ["sts:AssumeRole"]
    principals {
      type        = "Service"
      identifiers = ["ec2.amazonaws.com"]
    }
  }
}

resource "aws_iam_role" "app" {
  name               = "app-ec2-role"
  assume_role_policy = data.aws_iam_policy_document.ec2_assume.json
}

# 2) Permissions policy: what the role may do (least privilege)
data "aws_iam_policy_document" "s3_read" {
  statement {
    sid       = "ReadAssets"
    actions   = ["s3:GetObject", "s3:ListBucket"]
    resources = [
      aws_s3_bucket.assets.arn,
      "${aws_s3_bucket.assets.arn}/*",
    ]
  }
}

resource "aws_iam_policy" "s3_read" {
  name   = "app-s3-read"
  policy = data.aws_iam_policy_document.s3_read.json
}

resource "aws_iam_role_policy_attachment" "s3_read" {
  role       = aws_iam_role.app.name
  policy_arn = aws_iam_policy.s3_read.arn
}

# Attach an AWS-managed policy (e.g., for SSM Session Manager)
resource "aws_iam_role_policy_attachment" "ssm" {
  role       = aws_iam_role.app.name
  policy_arn = "arn:aws:iam::aws:policy/AmazonSSMManagedInstanceCore"
}

# 3) Instance profile = the "container" that connects a role to EC2
resource "aws_iam_instance_profile" "app" {
  name = "app-instance-profile"
  role = aws_iam_role.app.name
}

# 4) Use it
resource "aws_instance" "app" {
  ami                  = data.aws_ami.al2023.id
  instance_type        = "t3.micro"
  iam_instance_profile = aws_iam_instance_profile.app.name
}
```

**Notes / Tips:**

- The trust policy (`assume_role_policy`) and the permissions policy are two different things — a very common source of confusion.
- Avoid `"Action": "*"` / `"Resource": "*"`; grant the minimum permissions required.
- Prefer `aws_iam_policy_document` over `jsonencode` / heredoc JSON for syntax validation.

---

### 13.4 VPC (subnets, IGW, NAT, routes)

**Explanation:** A complete network: a VPC with **public** subnets (routed to an Internet Gateway) and **private** subnets (outbound-only through a NAT Gateway), spread over two availability zones.

**Example:**

```hcl
variable "vpc_cidr" {
  type    = string
  default = "10.0.0.0/16"
}

data "aws_availability_zones" "available" {
  state = "available"
}

locals {
  azs = slice(data.aws_availability_zones.available.names, 0, 2)
}

resource "aws_vpc" "main" {
  cidr_block           = var.vpc_cidr
  enable_dns_support   = true
  enable_dns_hostnames = true

  tags = { Name = "main-vpc" }
}

# ---- Subnets (one public + one private per AZ) ----
resource "aws_subnet" "public" {
  count                   = length(local.azs)
  vpc_id                  = aws_vpc.main.id
  cidr_block              = cidrsubnet(var.vpc_cidr, 8, count.index)          # 10.0.0.0/24, 10.0.1.0/24
  availability_zone       = local.azs[count.index]
  map_public_ip_on_launch = true

  tags = { Name = "public-${local.azs[count.index]}" }
}

resource "aws_subnet" "private" {
  count             = length(local.azs)
  vpc_id            = aws_vpc.main.id
  cidr_block        = cidrsubnet(var.vpc_cidr, 8, count.index + 10)           # 10.0.10.0/24, 10.0.11.0/24
  availability_zone = local.azs[count.index]

  tags = { Name = "private-${local.azs[count.index]}" }
}

# ---- Internet access for public subnets ----
resource "aws_internet_gateway" "igw" {
  vpc_id = aws_vpc.main.id
  tags   = { Name = "main-igw" }
}

resource "aws_route_table" "public" {
  vpc_id = aws_vpc.main.id

  route {
    cidr_block = "0.0.0.0/0"
    gateway_id = aws_internet_gateway.igw.id
  }

  tags = { Name = "public-rt" }
}

resource "aws_route_table_association" "public" {
  count          = length(aws_subnet.public)
  subnet_id      = aws_subnet.public[count.index].id
  route_table_id = aws_route_table.public.id
}

# ---- Outbound-only internet for private subnets (NAT) ----
resource "aws_eip" "nat" {
  domain     = "vpc"
  depends_on = [aws_internet_gateway.igw]
}

resource "aws_nat_gateway" "nat" {
  allocation_id = aws_eip.nat.id
  subnet_id     = aws_subnet.public[0].id          # NAT lives in a PUBLIC subnet
  tags          = { Name = "main-nat" }

  depends_on = [aws_internet_gateway.igw]
}

resource "aws_route_table" "private" {
  vpc_id = aws_vpc.main.id

  route {
    cidr_block     = "0.0.0.0/0"
    nat_gateway_id = aws_nat_gateway.nat.id
  }

  tags = { Name = "private-rt" }
}

resource "aws_route_table_association" "private" {
  count          = length(aws_subnet.private)
  subnet_id      = aws_subnet.private[count.index].id
  route_table_id = aws_route_table.private.id
}

output "vpc_id"             { value = aws_vpc.main.id }
output "public_subnet_ids"  { value = aws_subnet.public[*].id }
output "private_subnet_ids" { value = aws_subnet.private[*].id }
```

**Notes / Tips:**

- `cidrsubnet(prefix, newbits, netnum)` carves smaller subnets out of the VPC range automatically.
- A NAT Gateway costs money per hour **plus** per GB. For learning, destroy it after your test, or use one NAT only (as above).
- Production designs typically use one NAT per AZ for high availability.

---

### 13.5 Application Load Balancer + Auto Scaling

**Explanation:** Run a fleet of identical web servers that scale automatically behind a load balancer. Needs the VPC from 13.4 (`aws_vpc.main`, `aws_subnet.public`, `aws_subnet.private`).

**Example:**

```hcl
# ---- Security groups ----
resource "aws_security_group" "alb" {
  name   = "alb-sg"
  vpc_id = aws_vpc.main.id

  ingress {
    from_port   = 80
    to_port     = 80
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

resource "aws_security_group" "app" {
  name   = "app-sg"
  vpc_id = aws_vpc.main.id

  ingress {
    from_port       = 80
    to_port         = 80
    protocol        = "tcp"
    security_groups = [aws_security_group.alb.id]      # only the ALB may reach the app
  }
  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

# ---- Load balancer ----
resource "aws_lb" "web" {
  name               = "web-alb"
  load_balancer_type = "application"
  security_groups    = [aws_security_group.alb.id]
  subnets            = aws_subnet.public[*].id
}

resource "aws_lb_target_group" "web" {
  name     = "web-tg"
  port     = 80
  protocol = "HTTP"
  vpc_id   = aws_vpc.main.id

  health_check {
    path                = "/"
    healthy_threshold   = 2
    unhealthy_threshold = 3
    interval            = 15
  }
}

resource "aws_lb_listener" "http" {
  load_balancer_arn = aws_lb.web.arn
  port              = 80
  protocol          = "HTTP"

  default_action {
    type             = "forward"
    target_group_arn = aws_lb_target_group.web.arn
  }
}

# ---- Launch template + Auto Scaling Group ----
resource "aws_launch_template" "web" {
  name_prefix            = "web-"
  image_id               = data.aws_ami.al2023.id
  instance_type          = "t3.micro"
  vpc_security_group_ids = [aws_security_group.app.id]

  user_data = base64encode(<<-EOF
    #!/bin/bash
    dnf install -y nginx
    echo "Hello from $(hostname)" > /usr/share/nginx/html/index.html
    systemctl enable --now nginx
  EOF
  )

  tag_specifications {
    resource_type = "instance"
    tags          = { Name = "web-asg" }
  }
}

resource "aws_autoscaling_group" "web" {
  name                = "web-asg"
  min_size            = 2
  max_size            = 5
  desired_capacity    = 2
  vpc_zone_identifier = aws_subnet.private[*].id
  target_group_arns   = [aws_lb_target_group.web.arn]
  health_check_type   = "ELB"

  launch_template {
    id      = aws_launch_template.web.id
    version = "$Latest"
  }

  lifecycle {
    ignore_changes = [desired_capacity]
  }
}

# Scale on average CPU
resource "aws_autoscaling_policy" "cpu" {
  name                   = "cpu-target-tracking"
  autoscaling_group_name = aws_autoscaling_group.web.name
  policy_type            = "TargetTrackingScaling"

  target_tracking_configuration {
    predefined_metric_specification {
      predefined_metric_type = "ASGAverageCPUUtilization"
    }
    target_value = 50
  }
}

output "alb_dns_name" {
  value = aws_lb.web.dns_name
}
```

**Notes / Tips:**

- `user_data` in a launch template must be **base64-encoded**.
- Instances in private subnets need the NAT Gateway from 13.4 to install packages from the internet.
- After `apply`, wait 2–3 minutes for the health checks, then open the `alb_dns_name` in a browser and refresh — you'll see different hostnames.

---

### 13.6 RDS Database

**Explanation:** A managed PostgreSQL database in private subnets that only the application's security group can reach. The password is managed by AWS Secrets Manager, so it never appears in your code or `.tfvars`.

**Example:**

```hcl
resource "aws_db_subnet_group" "main" {
  name       = "main-db-subnets"
  subnet_ids = aws_subnet.private[*].id
}

resource "aws_security_group" "db" {
  name   = "db-sg"
  vpc_id = aws_vpc.main.id

  ingress {
    from_port       = 5432
    to_port         = 5432
    protocol        = "tcp"
    security_groups = [aws_security_group.app.id]       # only the app tier
  }
}

resource "aws_db_instance" "main" {
  identifier        = "app-db"
  engine            = "postgres"
  engine_version    = "16"
  instance_class    = "db.t3.micro"
  allocated_storage = 20
  storage_type      = "gp3"
  storage_encrypted = true

  db_name  = "appdb"
  username = "dbadmin"
  manage_master_user_password = true                   # AWS creates/rotates the password in Secrets Manager

  db_subnet_group_name   = aws_db_subnet_group.main.name
  vpc_security_group_ids = [aws_security_group.db.id]
  publicly_accessible    = false
  multi_az               = local.is_prod

  backup_retention_period = 7
  skip_final_snapshot     = !local.is_prod             # dev: skip; prod: keep a final snapshot
  final_snapshot_identifier = local.is_prod ? "app-db-final" : null
  deletion_protection     = local.is_prod
}

output "db_endpoint" {
  value = aws_db_instance.main.endpoint
}

output "db_secret_arn" {
  value = aws_db_instance.main.master_user_secret[0].secret_arn
}
```

**Notes / Tips:**

- RDS creation takes ~5–15 minutes; destroying can take a while too.
- If you set `password = var.db_password` instead, remember it is stored in plain text in the **state file**.
- RDS isn't free beyond the Free Tier limits — destroy it after testing.

---

### 13.7 Lambda Function

**Explanation:** Package a small Python function into a ZIP with the `archive_file` data source, give it an execution role, and deploy it with CloudWatch logging.

**Example:**

```python
# lambda/handler.py
def handler(event, context):
    return {"statusCode": 200, "body": "Hello from Lambda via Terraform!"}
```

```hcl
data "archive_file" "lambda_zip" {
  type        = "zip"
  source_dir  = "${path.module}/lambda"
  output_path = "${path.module}/build/lambda.zip"
}

data "aws_iam_policy_document" "lambda_assume" {
  statement {
    actions = ["sts:AssumeRole"]
    principals {
      type        = "Service"
      identifiers = ["lambda.amazonaws.com"]
    }
  }
}

resource "aws_iam_role" "lambda" {
  name               = "hello-lambda-role"
  assume_role_policy = data.aws_iam_policy_document.lambda_assume.json
}

resource "aws_iam_role_policy_attachment" "lambda_logs" {
  role       = aws_iam_role.lambda.name
  policy_arn = "arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole"
}

resource "aws_cloudwatch_log_group" "lambda" {
  name              = "/aws/lambda/hello"
  retention_in_days = 14
}

resource "aws_lambda_function" "hello" {
  function_name    = "hello"
  role             = aws_iam_role.lambda.arn
  runtime          = "python3.12"
  handler          = "handler.handler"            # file.function
  filename         = data.archive_file.lambda_zip.output_path
  source_code_hash = data.archive_file.lambda_zip.output_base64sha256   # redeploy when code changes
  timeout          = 10
  memory_size      = 128

  environment {
    variables = {
      ENVIRONMENT = var.environment
    }
  }

  depends_on = [aws_cloudwatch_log_group.lambda]
}

# Public HTTPS URL for quick testing
resource "aws_lambda_function_url" "hello" {
  function_name      = aws_lambda_function.hello.function_name
  authorization_type = "NONE"
}

output "lambda_url" {
  value = aws_lambda_function_url.hello.function_url
}
```

**Notes / Tips:**

- You need the `hashicorp/archive` provider; `terraform init` will download it automatically.
- Supported runtime names change over time — check the current list in the Lambda docs.
- `authorization_type = "NONE"` makes the function public; use `AWS_IAM` for anything non-demo.

---

### 13.8 DynamoDB Table

**Explanation:** A serverless NoSQL table with on-demand billing, a sort key, a secondary index, TTL, and point-in-time recovery.

**Example:**

```hcl
resource "aws_dynamodb_table" "orders" {
  name         = "orders-${var.environment}"
  billing_mode = "PAY_PER_REQUEST"
  hash_key     = "customer_id"
  range_key    = "order_id"

  attribute {
    name = "customer_id"
    type = "S"
  }

  attribute {
    name = "order_id"
    type = "S"
  }

  attribute {
    name = "status"
    type = "S"
  }

  global_secondary_index {
    name            = "status-index"
    hash_key        = "status"
    projection_type = "ALL"
  }

  ttl {
    attribute_name = "expires_at"
    enabled        = true
  }

  point_in_time_recovery {
    enabled = true
  }

  server_side_encryption {
    enabled = true
  }
}
```

**Notes / Tips:**

- Only attributes used in keys or indexes are declared in `attribute {}` blocks — DynamoDB is schemaless for everything else.
- `PAY_PER_REQUEST` is the easiest option for learning; use `PROVISIONED` with `read_capacity` / `write_capacity` for predictable workloads.

---

### 13.9 CloudWatch Alarm + SNS

**Explanation:** Send an email when an EC2 instance's CPU stays high.

**Example:**

```hcl
resource "aws_sns_topic" "alerts" {
  name = "ops-alerts"
}

resource "aws_sns_topic_subscription" "email" {
  topic_arn = aws_sns_topic.alerts.arn
  protocol  = "email"
  endpoint  = "you@example.com"          # AWS sends a confirmation email you must click
}

resource "aws_cloudwatch_metric_alarm" "high_cpu" {
  alarm_name          = "web-high-cpu"
  alarm_description   = "CPU above 80% for 10 minutes"
  namespace           = "AWS/EC2"
  metric_name         = "CPUUtilization"
  statistic           = "Average"
  period              = 300
  evaluation_periods  = 2
  threshold           = 80
  comparison_operator = "GreaterThanThreshold"

  dimensions = {
    InstanceId = aws_instance.web.id
  }

  alarm_actions = [aws_sns_topic.alerts.arn]
  ok_actions    = [aws_sns_topic.alerts.arn]
}
```

**Notes / Tips:**

- Terraform can't confirm email subscriptions for you; the recipient must click the link in the email.
- For Auto Scaling groups use the dimension `AutoScalingGroupName` instead of `InstanceId`.

---

## 14. Refactoring: `moved` and `import` Blocks

### moved block

**Explanation:** When you rename a resource or move it into a module, tell Terraform it's the **same object**, so it doesn't destroy and re-create it.

```hcl
# You renamed aws_instance.web  →  aws_instance.app
moved {
  from = aws_instance.web
  to   = aws_instance.app
}

# Moving into a module
moved {
  from = aws_instance.app
  to   = module.compute.aws_instance.app
}
```

### import block (Terraform 1.5+)

**Explanation:** Bring an **existing AWS resource** under Terraform control declaratively, and even generate starter code.

```hcl
import {
  to = aws_s3_bucket.legacy
  id = "my-existing-bucket-name"
}
```

```bash
# Generate the resource code automatically
terraform plan -generate-config-out=generated.tf

# Review generated.tf, copy it into your code, then
terraform apply
```

**Notes / Tips:**

- After either operation, `terraform plan` should show **no changes** (or only expected ones).
- You can delete `moved` / `import` blocks once everyone has applied them (keeping `moved` blocks a while helps teammates with older state).

---

## 15. Validation: preconditions and checks

**Explanation:** Add safety checks to catch wrong assumptions during `plan`/`apply`.

**Example:**

```hcl
resource "aws_instance" "web" {
  ami           = data.aws_ami.al2023.id
  instance_type = var.instance_type

  lifecycle {
    precondition {
      condition     = data.aws_ami.al2023.architecture == "x86_64"
      error_message = "The AMI must be x86_64 for this instance type."
    }

    postcondition {
      condition     = self.public_ip != ""
      error_message = "The instance did not get a public IP."
    }
  }
}

# A check block produces a warning, but doesn't stop apply
check "website_up" {
  data "http" "home" {
    url = "http://${aws_eip.web.public_ip}"
  }

  assert {
    condition     = data.http.home.status_code == 200
    error_message = "Website did not return HTTP 200."
  }
}
```

**Notes / Tips:**

- Use **variable `validation`** for checking user input, **preconditions** for assumptions about other resources/data, and **checks** for ongoing health-style validations.

---

## 16. Best Practices and Security

**Code quality**

```bash
terraform fmt -recursive      # format
terraform validate            # syntax check
# Optional linters/scanners (install separately):
tflint                        # catches provider-specific mistakes (wrong instance types, etc.)
checkov -d .                  # security scanning of IaC
trivy config .                # another security scanner
```

**Recommended `.gitignore`:**

```gitignore
# Local .terraform directories
**/.terraform/*

# State files
*.tfstate
*.tfstate.*

# Crash logs
crash.log
crash.*.log

# Plan files
*.tfplan
tfplan

# Variable files that may contain secrets
*.auto.tfvars
secrets.tfvars

# Override files
override.tf
override.tf.json
*_override.tf
*_override.tf.json

# CLI config
.terraformrc
terraform.rc
```

**Checklist**

|Area|Recommendation|
|---|---|
|State|Remote S3 backend with versioning, encryption, and locking; restrict access with IAM|
|Secrets|Never in `.tf` or Git; use `TF_VAR_*`, AWS Secrets Manager / SSM Parameter Store, or `manage_master_user_password`|
|Credentials|IAM roles / SSO / OIDC instead of long-lived access keys|
|Versions|Pin `required_version`, provider versions, and registry module versions; commit `.terraform.lock.hcl`|
|Naming & tags|Consistent names (`<project>-<env>-<resource>`), use `default_tags`|
|Safety|`prevent_destroy` on critical resources; always review `terraform plan` before `apply`|
|Structure|Small, focused modules; separate state per environment and per layer (network / data / app)|
|Security|Encrypt volumes/buckets/databases, block public S3 access, enforce IMDSv2, least-privilege IAM, tight security groups|
|Cost|Use Free Tier & small instance sizes for learning; set an AWS Budget alert; `terraform destroy` when done|
|CI/CD|`fmt -check` → `validate` → `plan -out` → manual approval → `apply tfplan`|

**Suggested learning order (project ideas)**

1. EC2 + Security Group (13.1)
2. S3 bucket with versioning/encryption (13.2)
3. IAM role for EC2 → S3 access (13.3)
4. Custom VPC with public/private subnets (13.4)
5. ALB + Auto Scaling group (13.5)
6. RDS in private subnets (13.6)
7. Lambda / DynamoDB (13.7, 13.8)
8. Modules + remote state + multiple environments (11, 12)

> **Reminder:** Always double-check resource arguments in the official [AWS provider documentation](https://registry.terraform.io/providers/hashicorp/aws/latest/docs) for the exact provider version you use — arguments get added, renamed, and deprecated over time.