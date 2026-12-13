# Terraform Commands — Detailed Examples

A practical companion to the Terraform command cheat sheet. Every command includes a **detailed explanation**, a **realistic example**, and **notes / tips**.

All examples assume a small AWS project like this one (unless stated otherwise):

```hcl
# main.tf
provider "aws" {
  region = "eu-west-1"
}

variable "instance_type" {
  type    = string
  default = "t2.micro"
}

resource "aws_instance" "web" {
  ami           = "ami-0c55b159cbfafe1f0"
  instance_type = var.instance_type

  tags = {
    Name = "web-server"
  }
}

output "web_public_ip" {
  value = aws_instance.web.public_ip
}
```

---

## Table of Contents

1. [Initialization](#1-initialization)
    - [terraform init](#terraform-init)
2. [Planning](#2-planning)
    - [terraform plan](#terraform-plan)
    - [terraform plan -out=path](#terraform-plan--outpath)
    - [terraform plan -destroy](#terraform-plan--destroy)
3. [Applying](#3-applying)
    - [terraform apply](#terraform-apply)
    - [terraform apply -auto-approve](#terraform-apply--auto-approve)
4. [Destroy](#4-destroy)
    - [terraform destroy](#terraform-destroy)
5. [Core / Other Commands](#5-core--other-commands)
    - [terraform get](#terraform-get)
    - [terraform fmt](#terraform-fmt)
    - [terraform validate](#terraform-validate)
    - [terraform console](#terraform-console)
    - [terraform graph](#terraform-graph)
    - [terraform import](#terraform-import)
    - [terraform output](#terraform-output)
    - [terraform refresh](#terraform-refresh)
    - [terraform taint](#terraform-taint)
    - [terraform untaint](#terraform-untaint)
6. [Variables and Output](#6-variables-and-output)
    - [terraform apply -var](#terraform-apply--var-variablevalue)
    - [terraform apply -var-file](#terraform-apply--var-filefoo)
    - [terraform output -json](#terraform-output--json)
7. [State Management](#7-state-management)
    - [terraform state list](#terraform-state-list)
    - [terraform state show](#terraform-state-show)
    - [terraform state mv](#terraform-state-mv)
    - [terraform state rm](#terraform-state-rm)
    - [terraform state pull](#terraform-state-pull)
    - [terraform state push](#terraform-state-push)
8. [Workspaces](#8-workspaces)
    - [terraform workspace new](#terraform-workspace-new)
    - [terraform workspace select](#terraform-workspace-select)
    - [terraform workspace list](#terraform-workspace-list)
    - [terraform workspace show](#terraform-workspace-show)
    - [terraform workspace delete](#terraform-workspace-delete)
9. [Import (arguments)](#9-import-arguments)
    - [terraform import [arguments] [address]](#terraform-import-arguments-address)
10. [Modules and Providers](#10-modules-and-providers)
    - [terraform providers](#terraform-providers)
    - [terraform providers schema -json](#terraform-providers-schema--json)
    - [terraform providers mirror](#terraform-providers-mirror)
11. [Debugging and Troubleshooting](#11-debugging-and-troubleshooting)
    - [TF_LOG](#tf_logtrace-terraform-apply)
    - [TF_LOG_PATH](#tf_log_pathpathtologfile-terraform-apply)
12. [Format and Validation (extra flags)](#12-format-and-validation-extra-flags)
    - [terraform fmt -check](#terraform-fmt--check)
    - [terraform fmt -diff](#terraform-fmt--diff)
    - [terraform validate -json](#terraform-validate--json)
13. [Terraform Cloud](#13-terraform-cloud)
    - [terraform login](#terraform-login)
    - [terraform logout](#terraform-logout)
14. [Miscellaneous](#14-miscellaneous)
    - [terraform version](#terraform-version)
    - [terraform force-unlock](#terraform-force-unlock)
    - [terraform 0.12upgrade](#terraform-012upgrade)
    - [terraform -install-autocomplete](#terraform--install-autocomplete)

---

## 1. Initialization

### terraform init

**Explanation:** Initializes the working directory that contains your Terraform configuration files. It downloads the required **providers** (e.g. `hashicorp/aws`), downloads any **modules** referenced in your code, configures the **backend** (where state is stored), and creates the `.terraform/` directory and the `.terraform.lock.hcl` dependency lock file. It is the first command you must run in a new or freshly cloned project, and it is safe to run many times.

**Example:**

```bash
$ terraform init

Initializing the backend...
Initializing provider plugins...
- Finding latest version of hashicorp/aws...
- Installing hashicorp/aws v5.31.0...
- Installed hashicorp/aws v5.31.0 (signed by HashiCorp)

Terraform has been successfully initialized!
```

Useful variations:

```bash
terraform init -upgrade          # upgrade providers/modules to the newest allowed versions
terraform init -reconfigure      # ignore saved backend config and reconfigure
terraform init -migrate-state    # move existing state to a newly configured backend
```

**Notes / Tips:**

- Re-run `init` whenever you add a provider, add or change a module `source`, or change the `backend` block.
- Commit `.terraform.lock.hcl` to Git (so teammates get the same provider versions) but **never** commit the `.terraform/` folder.
- If you see _"Error: Inconsistent dependency lock file"_, run `terraform init -upgrade`.

---

## 2. Planning

### terraform plan

**Explanation:** Creates an **execution plan**. Terraform reads the current state, refreshes it against the real infrastructure (unless disabled), compares it with your configuration, and prints exactly what it would **create (+)**, **change (~)**, or **destroy (-)**. Nothing is modified — it is a safe "dry run".

**Example:**

```bash
$ terraform plan

Terraform will perform the following actions:

  # aws_instance.web will be created
  + resource "aws_instance" "web" {
      + ami           = "ami-0c55b159cbfafe1f0"
      + instance_type = "t2.micro"
      + tags          = {
          + "Name" = "web-server"
        }
      ...
    }

Plan: 1 to add, 0 to change, 0 to destroy.
```

**Notes / Tips:**

- Always read the plan before applying — look carefully for unexpected `-/+` (destroy and re-create) lines.
- Use `-target=aws_instance.web` to limit the plan to one resource (for exceptional cases only).
- `-refresh=false` skips the refresh step and speeds up planning on big infrastructures.

---

### terraform plan -out=path

**Explanation:** Saves the generated plan to a file. You can later pass this exact file to `terraform apply`, which guarantees that **what you reviewed is exactly what gets applied**, even if the infrastructure or code changed in between. This is the recommended pattern for CI/CD pipelines.

**Example:**

```bash
# 1) Save the plan
terraform plan -out=tfplan

# 2) Apply exactly that plan (no confirmation prompt is asked)
terraform apply tfplan

# 3) Optional: inspect a saved plan in human-readable or JSON form
terraform show tfplan
terraform show -json tfplan > tfplan.json
```

**Notes / Tips:**

- A plan file can contain **sensitive values** in plain form — treat it like a secret and don't commit it.
- A saved plan becomes stale if the state changes before you apply it; Terraform will refuse to apply it.
- Add `tfplan` (or `*.tfplan`) to `.gitignore`.

---

### terraform plan -destroy

**Explanation:** Creates a plan in **destroy mode**: it shows everything Terraform would remove if you ran `terraform destroy`, without actually deleting anything. It is the safest way to preview a full teardown.

**Example:**

```bash
$ terraform plan -destroy

  # aws_instance.web will be destroyed
  - resource "aws_instance" "web" {
      - ami           = "ami-0c55b159cbfafe1f0" -> null
      - instance_type = "t2.micro" -> null
      ...
    }

Plan: 0 to add, 0 to change, 1 to destroy.
```

**Notes / Tips:**

- Combine with `-out` to save a destroy plan: `terraform plan -destroy -out=destroy.tfplan`, then `terraform apply destroy.tfplan`.
- Great for checking what a teardown of a dev/test environment will cost you in terms of deleted resources.

---

## 3. Applying

### terraform apply

**Explanation:** Applies the changes required to reach the desired state in your configuration. When run without a plan file, it first generates a fresh plan, shows it, and asks you to type `yes` to confirm. When you give it a saved plan file, it executes that plan directly.

**Example:**

```bash
$ terraform apply

Plan: 1 to add, 0 to change, 0 to destroy.

Do you want to perform these actions?
  Terraform will perform the actions described above.
  Only 'yes' will be accepted to approve.

  Enter a value: yes

aws_instance.web: Creating...
aws_instance.web: Creation complete after 33s [id=i-0abc123def4567890]

Apply complete! Resources: 1 added, 0 changed, 0 destroyed.

Outputs:

web_public_ip = "54.171.10.25"
```

**Notes / Tips:**

- Any resource that fails halfway stays recorded in state; fix the error and run `apply` again — Terraform continues from where it stopped.
- Useful flags: `-parallelism=n` (default 10 concurrent operations) and `-replace="aws_instance.web"` (force re-creation of one resource, the modern replacement for `taint`).

---

### terraform apply -auto-approve

**Explanation:** Runs `apply` but **skips the interactive "yes" confirmation**. It is mostly used in automation (CI/CD, scripts) where nobody is available to type a response.

**Example:**

```bash
terraform apply -auto-approve

# Combined with a variable file
terraform apply -auto-approve -var-file=prod.tfvars
```

**Notes / Tips:**

- Dangerous on a terminal: you will not get a chance to review the plan. In pipelines, run `plan -out=tfplan` in one step (with human approval) and `apply tfplan` in the next instead.
- The same flag exists for `terraform destroy -auto-approve`.

---

## 4. Destroy

### terraform destroy

**Explanation:** Destroys **all** the infrastructure managed by the current configuration and state. It is an alias for `terraform apply -destroy`: it builds a destroy plan, asks for confirmation, and then deletes the resources in the correct reverse-dependency order.

**Example:**

```bash
$ terraform destroy

  # aws_instance.web will be destroyed
  - resource "aws_instance" "web" { ... }

Plan: 0 to add, 0 to change, 1 to destroy.

Do you really want to destroy all resources?
  Enter a value: yes

aws_instance.web: Destroying... [id=i-0abc123def4567890]
aws_instance.web: Destruction complete after 31s

Destroy complete! Resources: 1 destroyed.
```

Destroy only one resource (and what depends on it):

```bash
terraform destroy -target=aws_instance.web
```

**Notes / Tips:**

- Preview first with `terraform plan -destroy`.
- Resources with `lifecycle { prevent_destroy = true }` will cause the command to fail on purpose — a handy safety net for databases and buckets.
- Resources removed from the code are destroyed by a normal `apply`; you don't need `destroy` for that.

---

## 5. Core / Other Commands

### terraform get

**Explanation:** Downloads and updates the **modules** referenced in the root module and stores them in `.terraform/modules`. It only handles modules (not providers) — `terraform init` already does this plus much more.

**Example:**

```hcl
# main.tf
module "vpc" {
  source  = "terraform-aws-modules/vpc/aws"
  version = "5.1.0"
  name    = "my-vpc"
  cidr    = "10.0.0.0/16"
}
```

```bash
$ terraform get
Downloading registry.terraform.io/terraform-aws-modules/vpc/aws 5.1.0 for vpc...
- vpc in .terraform/modules/vpc

# Re-download / update modules
terraform get -update
```

**Notes / Tips:**

- In day-to-day work you can simply use `terraform init`, which also fetches modules.
- `-update` re-checks the source for newer versions that satisfy your version constraint.

---

### terraform fmt

**Explanation:** Rewrites your `.tf` and `.tfvars` files to the **canonical Terraform style** (2-space indentation, aligned `=` signs, consistent spacing). It makes code reviews cleaner because formatting noise disappears.

**Example:**

Before:

```hcl
resource "aws_instance" "web" {
ami = "ami-0c55b159cbfafe1f0"
    instance_type   =   "t2.micro"
}
```

```bash
$ terraform fmt
main.tf
```

After:

```hcl
resource "aws_instance" "web" {
  ami           = "ami-0c55b159cbfafe1f0"
  instance_type = "t2.micro"
}
```

Format sub-directories too:

```bash
terraform fmt -recursive
```

**Notes / Tips:**

- The command prints the names of the files it changed.
- Add it as a Git pre-commit hook or a CI step (use `-check` there, see below).

---

### terraform validate

**Explanation:** Checks whether the configuration is **syntactically valid and internally consistent** (correct argument names, valid references between resources, correct types). It does **not** contact cloud APIs or remote state, so it works offline and runs very fast. `terraform init` must have been run first so provider schemas are available.

**Example:**

```bash
$ terraform validate
Success! The configuration is valid.
```

With an error (a typo in an argument name):

```bash
$ terraform validate
╷
│ Error: Unsupported argument
│
│   on main.tf line 9, in resource "aws_instance" "web":
│    9:   instanse_type = "t2.micro"
│
│ An argument named "instanse_type" is not expected here.
╵
```

**Notes / Tips:**

- Validate does not prove that the plan will succeed (e.g., invalid AMI IDs or missing IAM permissions are only discovered at plan/apply time).
- Perfect as the first CI check, right after `terraform init -backend=false`.

---

### terraform console

**Explanation:** Opens an **interactive console** where you can evaluate Terraform expressions against your current configuration and state. Ideal for testing built-in functions, variables, `for` expressions, or checking the attribute of an existing resource without applying anything.

**Example:**

```bash
$ terraform console
> 1 + 5
6
> upper("hello terraform")
"HELLO TERRAFORM"
> var.instance_type
"t2.micro"
> cidrhost("10.0.0.0/24", 5)
"10.0.0.5"
> aws_instance.web.public_ip
"54.171.10.25"
> [for n in ["a", "b", "c"] : upper(n)]
[
  "A",
  "B",
  "C",
]
> exit
```

One-liner (non-interactive):

```bash
echo 'length(["x","y","z"])' | terraform console
```

**Notes / Tips:**

- Exit with `exit` or `Ctrl+D`.
- The console takes a **state lock** while open, so it can block other operations in a shared backend.
- Resource attributes are only available if the resource already exists in the state.

---

### terraform graph

**Explanation:** Generates a visual **dependency graph** of your configuration (or of a plan) in the DOT language. It shows how resources, variables, and providers depend on each other, which is useful for understanding and documenting complex setups. You convert the output into an image with Graphviz.

**Example:**

```bash
# Install Graphviz (Ubuntu)
sudo apt install graphviz -y

# Create a PNG image of the dependency graph
terraform graph | dot -Tpng > graph.png

# Graph of a specific saved plan
terraform graph -plan=tfplan | dot -Tsvg > plan-graph.svg
```

**Notes / Tips:**

- Large projects produce huge graphs; use `-type=plan` / `-type=apply` to narrow them.
- You can also paste the DOT text into an online Graphviz viewer if you can't install Graphviz locally.

---

### terraform import

**Explanation:** Brings an **existing real-world resource** (created manually or by another tool) under Terraform management by writing it into the state file. You must first write a matching `resource` block; `import` links that block to the real object by its ID. (See [section 9](#9-import-arguments) for the argument syntax in detail.)

**Example:**

```hcl
# 1) Write the empty resource block first
resource "aws_instance" "new_server" {
  # arguments will be filled in after the import
}
```

```bash
# 2) Import the EC2 instance with ID i-0abc123def4567890
$ terraform import aws_instance.new_server i-0abc123def4567890

aws_instance.new_server: Importing from ID "i-0abc123def4567890"...
aws_instance.new_server: Import prepared!
aws_instance.new_server: Refreshing state... [id=i-0abc123def4567890]

Import successful!

# 3) Run plan and adjust your code until it shows "No changes"
terraform plan
```

**Notes / Tips:**

- `import` only updates the **state**; it does not generate code for you (unless you use the newer `import` blocks with `-generate-config-out`).
- The ID format is different per resource type — check the "Import" section in the provider's documentation.

---

### terraform output

**Explanation:** Reads **output values** from the state file and prints them. With no arguments it prints all root-module outputs; with a name it prints just that value. Handy for scripts that need an IP address, URL, or ID produced by Terraform.

**Example:**

```bash
$ terraform output
web_public_ip = "54.171.10.25"

$ terraform output web_public_ip
"54.171.10.25"

# Raw value without quotes, great for shell scripts
$ terraform output -raw web_public_ip
54.171.10.25

# Use it in a script
ssh ubuntu@$(terraform output -raw web_public_ip)
```

**Notes / Tips:**

- Outputs marked `sensitive = true` are hidden in the normal listing; request them by name to see them.
- `-raw` works only for simple string/number/bool values.

---

### terraform refresh

**Explanation:** Updates the **state file** to match the real infrastructure (for example if someone changed a resource manually in the console). It does not modify your infrastructure.

**Example:**

```bash
$ terraform refresh
aws_instance.web: Refreshing state... [id=i-0abc123def4567890]

Outputs:

web_public_ip = "54.171.10.25"
```

**Notes / Tips:**

- `terraform refresh` is **deprecated**. Use the safer equivalent: `terraform apply -refresh-only` (or `terraform plan -refresh-only` to preview), which shows the proposed state changes and asks for approval.
- `terraform plan` and `apply` already refresh automatically, so you rarely need this by hand.

---

### terraform taint

**Explanation:** Manually marks a resource as **tainted** (damaged/untrustworthy). On the next `apply`, Terraform will destroy and re-create it. Useful when a resource is in a bad state that Terraform cannot detect on its own.

**Example:**

```bash
$ terraform taint aws_instance.web
Resource instance aws_instance.web has been marked as tainted.

$ terraform plan
  # aws_instance.web is tainted, so must be replaced
-/+ resource "aws_instance" "web" { ... }

Plan: 1 to add, 0 to change, 1 to destroy.
```

**Notes / Tips:**

- `terraform taint` is **deprecated** since Terraform 0.15.2. Prefer the single-step, reviewable alternative: `terraform apply -replace="aws_instance.web"`
- The taint is stored in state and persists until the resource is replaced or untainted.

---

### terraform untaint

**Explanation:** Removes the **tainted** mark from a resource, so Terraform considers it healthy again and will not re-create it on the next apply.

**Example:**

```bash
$ terraform untaint aws_instance.web
Resource instance aws_instance.web has been successfully untainted.

$ terraform plan
No changes. Your infrastructure matches the configuration.
```

**Notes / Tips:**

- Also useful when a resource was automatically tainted because a provisioner failed, but you checked and the resource is actually fine.

---

## 6. Variables and Output

### terraform apply -var 'variable=value'

**Explanation:** Sets the value of an **input variable** directly on the command line, overriding defaults and `terraform.tfvars`. Repeat `-var` to set more than one variable.

**Example:**

```bash
# Single variable
terraform apply -var 'instance_type=t3.small'

# Multiple variables
terraform apply -var 'instance_type=t3.small' -var 'region=eu-central-1'

# Complex types (list/map) need HCL syntax and careful quoting
terraform apply -var 'azs=["eu-west-1a","eu-west-1b"]'
```

**Notes / Tips:**

- Values typed on the command line end up in your **shell history** — don't pass secrets this way. Use `export TF_VAR_db_password=...` or a secrets manager.
- Precedence (high → low): `-var` / `-var-file` → `*.auto.tfvars` → `terraform.tfvars` → `TF_VAR_*` environment variables → variable `default`.

---

### terraform apply -var-file=foo

**Explanation:** Loads variable values from a **file** (usually `*.tfvars`). It is the standard way to keep separate settings for each environment (dev, staging, prod) while using the same code.

**Example:**

```hcl
# prod.tfvars
instance_type = "t3.large"
environment   = "prod"
```

```bash
terraform plan  -var-file=prod.tfvars
terraform apply -var-file=prod.tfvars

# Multiple files (later files win)
terraform apply -var-file=common.tfvars -var-file=prod.tfvars
```

**Notes / Tips:**

- Files named `terraform.tfvars` or `*.auto.tfvars` are loaded automatically — no flag needed.
- Add secret-containing `*.tfvars` files to `.gitignore`.

---

### terraform output -json

**Explanation:** Prints outputs in **JSON** format, which is machine-readable and easy to parse with tools such as `jq`.

**Example:**

```bash
$ terraform output -json
{
  "web_public_ip": {
    "sensitive": false,
    "type": "string",
    "value": "54.171.10.25"
  }
}

# Extract a single value with jq
terraform output -json | jq -r '.web_public_ip.value'
```

**Notes / Tips:**

- Unlike the normal listing, `-json` shows the real value of **sensitive** outputs, so be careful where you log it.
- Ideal for feeding Terraform outputs into Ansible inventories, CI variables, or other scripts.

---

## 7. State Management

> The **state file** (`terraform.tfstate`) maps your code to real resources. Treat state commands carefully and **back up your state** before changing it manually.

### terraform state list

**Explanation:** Lists the addresses of every resource tracked in the state. A quick way to see what Terraform manages.

**Example:**

```bash
$ terraform state list
aws_instance.web
aws_s3_bucket.logs
module.vpc.aws_vpc.this[0]
module.vpc.aws_subnet.public[0]
module.vpc.aws_subnet.public[1]

# Filter by address prefix
$ terraform state list module.vpc
```

**Notes / Tips:**

- The addresses shown here are exactly what you pass to `state show`, `state mv`, `state rm`, `taint`, `-target`, and `-replace`.

---

### terraform state show

**Explanation:** Displays all the recorded attributes of a **single** resource from the state, such as IDs, IP addresses, tags, and ARNs.

**Example:**

```bash
$ terraform state show aws_instance.web
# aws_instance.web:
resource "aws_instance" "web" {
    ami           = "ami-0c55b159cbfafe1f0"
    arn           = "arn:aws:ec2:eu-west-1:123456789012:instance/i-0abc123def4567890"
    id            = "i-0abc123def4567890"
    instance_type = "t2.micro"
    public_ip     = "54.171.10.25"
    tags          = {
        "Name" = "web-server"
    }
}
```

**Notes / Tips:**

- Great for finding attributes you want to expose as outputs.
- For indexed resources quote the address: `terraform state show 'aws_instance.web[0]'` or `'aws_s3_bucket.b["logs"]'`.

---

### terraform state mv

**Explanation:** Moves (renames) an item **inside the state** without touching the real infrastructure. Use it when you rename a resource in code, move it into a module, or move it between state files — otherwise Terraform would try to destroy the old one and create a new one.

**Example:**

```bash
# You renamed aws_instance.web to aws_instance.app in your code:
$ terraform state mv aws_instance.web aws_instance.app
Move "aws_instance.web" to "aws_instance.app"
Successfully moved 1 object(s).

# Move a resource into a module
terraform state mv aws_instance.app module.compute.aws_instance.app
```

**Notes / Tips:**

- Always run `terraform plan` afterwards — you want to see **"No changes"**.
- In Terraform 1.1+ you can use a declarative `moved { from = ... to = ... }` block in code instead, which is reviewable and shareable with your team.

---

### terraform state rm

**Explanation:** Removes an item from the state so Terraform **stops managing it**. The real resource is **not** deleted — it just becomes "unmanaged".

**Example:**

```bash
$ terraform state rm aws_instance.web
Removed aws_instance.web
Successfully removed 1 resource instance(s).

# After this, delete (or comment out) the resource block in main.tf,
# otherwise the next apply will try to create it again.
```

**Notes / Tips:**

- Typical uses: handing a resource over to another Terraform project, or letting Terraform forget something you want to keep but manage by hand.
- Combine with `terraform import` in the other project to transfer ownership.

---

### terraform state pull

**Explanation:** Downloads the current state from the configured backend (local or remote) and prints it as JSON to standard output. Perfect for **backups** and for inspecting a remote state.

**Example:**

```bash
# Save a backup copy
terraform state pull > backup-$(date +%F).tfstate

# Inspect with jq
terraform state pull | jq '.resources[].type' | sort | uniq -c
```

**Notes / Tips:**

- Take a backup like this before any risky state operation (`mv`, `rm`, `push`, `import`).
- State can contain secrets — store the backup securely.

---

### terraform state push

**Explanation:** Uploads a **local state file** to the configured (remote) backend, overwriting the remote state. It is a low-level recovery tool.

**Example:**

```bash
terraform state push backup-2026-12-01.tfstate
```

**Notes / Tips:**

- Terraform refuses to push if the local state has a lower serial number or a different lineage than the remote one — this protects you from accidental overwrites.
- `-force` bypasses those checks; use it only if you fully understand the consequences.

---

## 8. Workspaces

> Workspaces let you keep **multiple, separate state files** for the same configuration — handy for simple dev / staging / prod separation.

### terraform workspace new

**Explanation:** Creates a new workspace and **switches to it immediately**. The new workspace starts with an empty state.

**Example:**

```bash
$ terraform workspace new dev
Created and switched to workspace "dev"!

You're now on a new, empty workspace. Workspaces isolate their state,
so if you run "terraform plan" Terraform will not see any existing state
for this configuration.
```

**Notes / Tips:**

- Reference the name in code with `terraform.workspace`, e.g. `Name = "web-${terraform.workspace}"`.
- Every project starts with the `default` workspace.

---

### terraform workspace select

**Explanation:** Switches to an existing workspace. Every following `plan` / `apply` works against that workspace's state.

**Example:**

```bash
$ terraform workspace select prod
Switched to workspace "prod".

$ terraform apply -var-file=prod.tfvars
```

**Notes / Tips:**

- Double check which workspace you are in before `apply` or `destroy` — mistakes here hit the wrong environment.

---

### terraform workspace list

**Explanation:** Lists all workspaces. The current one is marked with an asterisk (`*`).

**Example:**

```bash
$ terraform workspace list
  default
  dev
* prod
  staging
```

**Notes / Tips:**

- Workspace state files live under `terraform.tfstate.d/<name>/` for the local backend, or under an `env:/<name>/` path in remote backends such as S3.

---

### terraform workspace show

**Explanation:** Prints the **name of the current workspace** only. Easy to use inside scripts.

**Example:**

```bash
$ terraform workspace show
prod

# In a script
if [ "$(terraform workspace show)" = "prod" ]; then
  echo "Careful, this is production!"
fi
```

**Notes / Tips:**

- Add the output of this command to your shell prompt to avoid running commands in the wrong environment.

---

### terraform workspace delete

**Explanation:** Deletes a workspace and its state. You cannot delete the workspace you are currently in, nor the `default` workspace.

**Example:**

```bash
terraform workspace select default
terraform workspace delete dev
# Deleted workspace "dev"!
```

**Notes / Tips:**

- If the workspace still tracks resources, Terraform refuses to delete it (to avoid orphaned infrastructure). Run `terraform destroy` inside it first, or use `-force` if you really want to discard the state.

---

## 9. Import (arguments)

### terraform import [arguments] [address]

**Explanation:** The general syntax is `terraform import [options] ADDRESS ID`:

- **ADDRESS** — the resource address in your code (e.g. `aws_s3_bucket.logs`).
- **ID** — the real-world identifier defined by the provider (bucket name, instance ID, etc.).

Common arguments include `-var` / `-var-file` (when the provider needs variables), `-var-file`, `-config=path`, `-input=false`, and `-lock=false`.

**Example:**

```hcl
resource "aws_s3_bucket" "logs" {
  bucket = "my-company-logs"
}
```

```bash
# Import an existing S3 bucket
$ terraform import aws_s3_bucket.logs my-company-logs
aws_s3_bucket.logs: Import successful!

# Import into a resource created with count / for_each
terraform import 'aws_instance.web[0]' i-0abc123def4567890
terraform import 'aws_s3_bucket.b["logs"]' my-company-logs

# Pass variables needed for provider configuration
terraform import -var-file=prod.tfvars aws_instance.new_server i-0abc123def4567890
```

**Notes / Tips:**

- Quote addresses containing brackets or quotes so your shell doesn't interpret them.
- Since Terraform 1.5 you can use declarative `import { to = ..., id = ... }` blocks and generate starter code with `terraform plan -generate-config-out=generated.tf`.
- After importing, run `terraform plan` and edit your code until it reports **no changes**.

---

## 10. Modules and Providers

### terraform providers

**Explanation:** Prints a **tree of the providers** required by the configuration and each of its modules, including their version constraints. It helps you understand where each provider requirement comes from.

**Example:**

```bash
$ terraform providers

Providers required by configuration:
.
├── provider[registry.terraform.io/hashicorp/aws] ~> 5.0
└── module.vpc
    └── provider[registry.terraform.io/hashicorp/aws] >= 4.0

Providers required by state:

    provider[registry.terraform.io/hashicorp/aws]
```

**Notes / Tips:**

- Good for debugging "provider version conflict" errors between modules.

---

### terraform providers schema -json

**Explanation:** Outputs the **full schema** (all resources, data sources, and their arguments/attributes) of the providers in your configuration, in JSON. It is used by tooling such as editors and linters, and is handy for exploring a provider offline.

**Example:**

```bash
# Dump the whole schema (very large)
terraform providers schema -json > schema.json

# List all resource types of the AWS provider that start with "aws_s3"
terraform providers schema -json \
  | jq -r '.provider_schemas["registry.terraform.io/hashicorp/aws"].resource_schemas | keys[]' \
  | grep '^aws_s3'
```

**Notes / Tips:**

- Requires `terraform init` first.
- Output can be tens of megabytes for big providers; always filter it with `jq`.

---

### terraform providers mirror

**Explanation:** Downloads the providers your configuration needs into a **local directory**, creating a filesystem mirror. It is used for **air-gapped / offline environments** or to speed up CI by avoiding repeated downloads.

**Example:**

```bash
# Create the mirror
terraform providers mirror ./terraform-mirror

# Later, on the offline machine, install only from the mirror
terraform init -plugin-dir=./terraform-mirror
```

**Notes / Tips:**

- Use `-platform=linux_amd64` to download binaries for a platform other than your own: `terraform providers mirror -platform=linux_amd64 ./terraform-mirror`.
- You can also point Terraform to the mirror permanently using a `provider_installation` block in `~/.terraformrc`.

---

## 11. Debugging and Troubleshooting

### TF_LOG=TRACE terraform apply

**Explanation:** `TF_LOG` is an **environment variable** that turns on detailed logging. Levels from most to least verbose: `TRACE`, `DEBUG`, `INFO`, `WARN`, `ERROR`. Logs are printed to the console (stderr). It is the first tool to reach for when a provider returns confusing API errors.

**Example:**

```bash
# Verbose logging for a single command
TF_LOG=TRACE terraform apply

# Less noisy
TF_LOG=DEBUG terraform plan

# Enable for the whole shell session
export TF_LOG=INFO
terraform plan
unset TF_LOG      # turn it off again
```

Example of what you may see:

```text
2026-12-07T10:15:22.123+0200 [DEBUG] provider.terraform-provider-aws: Sending Request: Action=RunInstances ...
2026-12-07T10:15:23.456+0200 [DEBUG] provider.terraform-provider-aws: Response: HTTP 400 InvalidAMIID.NotFound
```

**Notes / Tips:**

- `TRACE` output is huge and may include **secrets** (tokens, request bodies) — redact before sharing.
- Use `TF_LOG_CORE` and `TF_LOG_PROVIDER` to control Terraform core logs and provider logs separately.

---

### TF_LOG_PATH=path/to/logfile terraform apply

**Explanation:** Writes the logs to a **file** instead of printing them to the console. It must be used together with `TF_LOG`; otherwise nothing is logged. New logs are appended to the file.

**Example:**

```bash
TF_LOG=DEBUG TF_LOG_PATH=./terraform-debug.log terraform apply

# Look at the result
grep -i "error" terraform-debug.log
tail -f terraform-debug.log
```

**Notes / Tips:**

- Add `*.log` to `.gitignore`.
- Delete the old log before a new run if you want a clean file: `rm -f terraform-debug.log`.

---

## 12. Format and Validation (extra flags)

### terraform fmt -check

**Explanation:** Checks whether your files are correctly formatted **without changing them**. If any file needs formatting, the files are listed and the command exits with a non-zero code — ideal for CI pipelines.

**Example:**

```bash
$ terraform fmt -check
main.tf
$ echo $?
3

# Recursive check in a CI job
terraform fmt -check -recursive || { echo "Please run terraform fmt"; exit 1; }
```

**Notes / Tips:**

- Exit code `0` means everything is formatted; `3` means at least one file needs formatting.

---

### terraform fmt -diff

**Explanation:** Shows a **diff** of the formatting changes Terraform would make. By default it also rewrites the files; combine it with `-check` to only preview.

**Example:**

```bash
$ terraform fmt -diff -check
main.tf
--- old/main.tf
+++ new/main.tf
@@ -1,4 +1,4 @@
 resource "aws_instance" "web" {
-ami = "ami-0c55b159cbfafe1f0"
-    instance_type   =   "t2.micro"
+  ami           = "ami-0c55b159cbfafe1f0"
+  instance_type = "t2.micro"
 }
```

**Notes / Tips:**

- Useful in pull-request pipelines to show reviewers exactly what needs fixing.

---

### terraform validate -json

**Explanation:** Runs validation and prints the result as **JSON**, so tools (CI dashboards, editors, scripts) can parse errors and warnings reliably.

**Example:**

```bash
$ terraform validate -json
{
  "format_version": "1.0",
  "valid": false,
  "error_count": 1,
  "warning_count": 0,
  "diagnostics": [
    {
      "severity": "error",
      "summary": "Unsupported argument",
      "detail": "An argument named \"instanse_type\" is not expected here.",
      "range": { "filename": "main.tf", "start": { "line": 9 } }
    }
  ]
}

# Use the result in a script
terraform validate -json | jq -r '.valid'
```

**Notes / Tips:**

- The exit code is still non-zero when the configuration is invalid, so CI will fail correctly.

---

## 13. Terraform Cloud

### terraform login

**Explanation:** Obtains an **API token** for Terraform Cloud / HCP Terraform (default host `app.terraform.io`) or Terraform Enterprise, and saves it in `~/.terraform.d/credentials.tfrc.json`. This lets you use remote backends and the private module registry.

**Example:**

```bash
$ terraform login
Terraform will request an API token for app.terraform.io using your browser.

   Open the following URL to access the tokens page for app.terraform.io:
   https://app.terraform.io/app/settings/tokens?source=terraform-login

   Enter the token: ********

Success! Terraform has obtained and saved an API token.

# For a self-hosted Terraform Enterprise
terraform login tfe.mycompany.com
```

**Notes / Tips:**

- In CI, don't use `login`; set the `TF_TOKEN_app_terraform_io` environment variable instead.
- Usually used together with a `cloud { ... }` block (or `backend "remote"`) in your configuration.

---

### terraform logout

**Explanation:** Removes the **locally stored credentials** for the given host (default `app.terraform.io`). It does not revoke the token on the server.

**Example:**

```bash
$ terraform logout
Removing the stored credentials for app.terraform.io from the following file:
    /home/user/.terraform.d/credentials.tfrc.json

Success! Terraform has removed the stored API token for app.terraform.io.

# Self-hosted
terraform logout tfe.mycompany.com
```

**Notes / Tips:**

- To fully invalidate the token, also delete it from the _Tokens_ page in the Terraform Cloud UI.

---

## 14. Miscellaneous

### terraform version

**Explanation:** Prints the installed **Terraform version**, the platform, and the versions of all providers recorded for the current directory. It also tells you when a newer Terraform version is available.

**Example:**

```bash
$ terraform version
Terraform v1.6.6
on linux_amd64
+ provider registry.terraform.io/hashicorp/aws v5.31.0

Your version of Terraform is out of date! The latest version
is 1.7.0. You can update by downloading from https://www.terraform.io/downloads.html

# Short form
terraform -version

# JSON form
terraform version -json
```

**Notes / Tips:**

- Pin the version in code with `required_version = ">= 1.5.0"` inside the `terraform {}` block to keep the team consistent.

---

### terraform force-unlock

**Explanation:** Manually releases a **state lock** that is stuck — for example, when a run crashed or a CI job was killed halfway and the lock in S3/DynamoDB, Consul, or Terraform Cloud was never released. It does not modify your infrastructure.

**Example:**

```bash
# A stuck lock produces an error like this:
# Error acquiring the state lock
#   Lock Info:
#     ID:        6f1a5d8c-9e3b-4c1f-9a2e-1b2c3d4e5f60
#     Operation: OperationTypeApply
#     Who:       user@laptop

$ terraform force-unlock 6f1a5d8c-9e3b-4c1f-9a2e-1b2c3d4e5f60
Do you really want to force-unlock?
  Enter a value: yes

Terraform state has been successfully unlocked!

# Skip the prompt
terraform force-unlock -force 6f1a5d8c-9e3b-4c1f-9a2e-1b2c3d4e5f60
```

**Notes / Tips:**

- **Make sure nobody is actually running Terraform** before unlocking; unlocking an active run can corrupt state.
- The `LOCK_ID` comes from the error message. The optional `[DIR]` argument is the configuration directory (defaults to the current one).

---

### terraform 0.12upgrade

**Explanation:** A **legacy** helper that rewrote configuration written for Terraform 0.11 into the new HCL2 syntax introduced in Terraform 0.12 (for example removing unnecessary `"${...}"` interpolation wrappers).

**Example:**

```bash
# Only worked when run with Terraform 0.12.x
$ terraform 0.12upgrade

This command will rewrite the configuration files in the given directory so
that they use the new syntax features from Terraform v0.12, and will identify
any constructs that may need to be adjusted for correct operation.

Would you like to go ahead with the upgrade? (y/N) y
```

Before / after:

```hcl
# 0.11 syntax
instance_type = "${var.instance_type}"

# 0.12+ syntax
instance_type = var.instance_type
```

**Notes / Tips:**

- This command was **removed in Terraform 0.13**. If you have very old code, install Terraform 0.12.x, run the upgrade, and then move forward version by version.
- Today `terraform fmt` and `terraform validate` cover most syntax-cleanup needs.

---

### terraform -install-autocomplete

**Explanation:** Installs **tab-completion** for the `terraform` command in your shell (bash or zsh). After installing and restarting the shell, pressing `Tab` completes commands and flags.

**Example:**

```bash
$ terraform -install-autocomplete
# It adds a line like this to ~/.bashrc or ~/.zshrc:
# complete -C /usr/local/bin/terraform terraform

# Reload your shell
source ~/.bashrc

# Now try it:
terraform ap<TAB>      # → terraform apply
terraform work<TAB>    # → terraform workspace
```

To remove it:

```bash
terraform -uninstall-autocomplete
```

**Notes / Tips:**

- Works only for bash and zsh; you need to log out and back in (or `source` your profile) for it to take effect.
- Run it once per machine/user — running it twice reports that it is already installed.

---

## Quick Reference — Typical Workflow

```bash
terraform init                      # 1. prepare the directory
terraform fmt -recursive            # 2. format the code
terraform validate                  # 3. check syntax
terraform plan -out=tfplan          # 4. review what will change
terraform apply tfplan              # 5. apply exactly that plan
terraform output                    # 6. read results
terraform destroy                   # 7. clean up when finished
```

> **Reminder:** Always check the [official documentation](https://developer.hashicorp.com/terraform/cli/commands) for the exact behavior of your Terraform version — some commands (`taint`, `refresh`, `0.12upgrade`) are deprecated or removed in newer releases.