---
obsidian-auto-headings: true
---
# Terraform Language — Complete Syntax Guide

## Introduction to Terraform and HCL

Terraform is an Infrastructure as Code (IaC) tool used to provision and manage infrastructure through declarative configuration files.

Terraform configuration files typically use the `.tf` extension and are written using HashiCorp Configuration Language (HCL).

### Basic Terraform File Structure

A Terraform project can contain:

```
terraform-project/
├── main.tf
├── variables.tf
├── locals.tf
├── outputs.tf
├── providers.tf
├── versions.tf
├── terraform.tfvars
└── modules/
```

|File|Purpose|
|---|---|
|`main.tf`|Main infrastructure resources|
|`variables.tf`|Input variable declarations|
|`locals.tf`|Local values and expressions|
|`outputs.tf`|Output values|
|`providers.tf`|Provider configuration|
|`versions.tf`|Terraform and provider version requirements|
|`terraform.tfvars`|Input variable values|
|`modules/`|Reusable Terraform configurations|

Terraform loads all `.tf` files in the same directory as one configuration.

The file names are organizational conventions, not mandatory language rules.

---

# Basic HCL Syntax

## Blocks

A block is a fundamental building unit in Terraform.

General syntax:

```
block_type "label_1" "label_2" {
  argument = value
}
```

Example:

```
resource "aws_instance" "web_server" {
  ami           = var.ami_id
  instance_type = var.instance_type
}
```

Breakdown:

|Component|Meaning|
|---|---|
|`resource`|Block type|
|`aws_instance`|Resource type|
|`web_server`|Local resource name|
|`{ }`|Block body|
|`ami`|Argument|
|`var.ami_id`|Argument value|

Not every block has the same number of labels.

Examples:

```
terraform {
}

provider "aws" {
}

resource "aws_instance" "web_server" {
}

variable "instance_type" {
}

output "instance_id" {
}

locals {
}
```

## Arguments

Arguments assign values to configuration properties.

Syntax:

```
argument_name = value
```

Examples:

```
instance_type = "t3.micro"
monitoring    = true
instance_count = 3
```

## Nested Blocks

Some Terraform resources contain nested blocks.

Example:

```
resource "aws_instance" "web_server" {
  ami           = var.ami_id
  instance_type = "t3.micro"

  root_block_device {
    volume_size = 20
    volume_type = "gp3"
  }
}
```

Here, `root_block_device` is a nested block, not an ordinary map argument.

## Comments

Terraform supports three common comment styles:

```
# Single-line comment

// Single-line comment

/*
Multi-line
comment
*/
```

Recommended style:

```
# Configure the EC2 instance
resource "aws_instance" "web_server" {
  ami = var.ami_id
}
```

---

# Terraform Data Types

Terraform supports several fundamental data types.

## String

A string represents text.

```
variable "environment" {
  type    = string
  default = "dev"
}
```

Usage:

```
environment = "production"
```

## Number

A number represents numeric values.

```
variable "instance_count" {
  type    = number
  default = 3
}
```

Numbers can be integers or decimals:

```
instance_count = 3
volume_size    = 20
threshold      = 75.5
```

## Bool

A Boolean represents `true` or `false`.

```
variable "enable_monitoring" {
  type    = bool
  default = false
}
```

Usage:

```
monitoring = var.enable_monitoring
```

## List

A list is an ordered collection of values of the same element type.

```
variable "availability_zones" {
  type = list(string)

  default = [
    "eu-central-1a",
    "eu-central-1b",
    "eu-central-1c"
  ]
}
```

Access an element:

```
var.availability_zones[0]
```

Result:

```
eu-central-1a
```

List indexes start at zero.

## Set

A set is a collection of unique values without a guaranteed order.

```
variable "allowed_ports" {
  type = set(number)

  default = [
    80,
    443,
    8080
  ]
}
```

A set does not preserve duplicate values.

For example:

```
toset([80, 443, 80])
```

Produces a set containing:

```
80
443
```

Do not rely on set element ordering.

## Map

A map stores key-value pairs.

```
variable "common_tags" {
  type = map(string)

  default = {
    Environment = "dev"
    Project     = "terraform-lab"
    Team        = "devops"
  }
}
```

Access values using keys:

```
var.common_tags["Environment"]
```

Result:

```
dev
```

Another valid form:

```
var.common_tags.Environment
```

Bracket notation is particularly useful when keys contain special characters or are dynamically selected.

## Tuple

A tuple is an ordered collection whose elements can have different types.

```
variable "server_configuration" {
  type = tuple([
    string,
    number,
    bool
  ])

  default = [
    "t3.micro",
    20,
    true
  ]
}
```

Access:

```
var.server_configuration[0]
```

Result:

```
t3.micro
```

## Object

An object contains named attributes with specified types.

```
variable "server_config" {
  type = object({
    instance_type = string
    volume_size   = number
    monitoring    = bool
  })

  default = {
    instance_type = "t3.micro"
    volume_size   = 20
    monitoring    = false
  }
}
```

Access:

```
var.server_config.instance_type
var.server_config.volume_size
var.server_config.monitoring
```

## Dynamic Type: any

The `any` type is a special type constraint that allows Terraform to infer a suitable type from the supplied value.

```
variable "configuration" {
  type = any
}
```

Use it only when a specific type constraint is not practical.

Prefer explicit types such as `string`, `number`, `list(string)`, or `object({...})` whenever possible.

## Null

`null` represents the absence of a value.

```
variable "public_ip" {
  type    = string
  default = null
}
```

A resource argument may interpret `null` as omitted, depending on that argument's schema.

---

# Variables

Variables allow users to provide input values to Terraform configurations.

## Variable Declaration

Syntax:

```
variable "variable_name" {
  description = "Description"
  type        = string
  default     = "value"
}
```

Example:

```
variable "instance_type" {
  description = "EC2 instance type"
  type        = string
  default     = "t3.micro"
}
```

## Variable Types

Examples:

```
variable "instance_count" {
  type = number
}

variable "instance_type" {
  type = string
}

variable "enable_monitoring" {
  type = bool
}

variable "availability_zones" {
  type = list(string)
}

variable "common_tags" {
  type = map(string)
}
```

## Required Variables

A variable without a default is required unless a value is supplied through another supported input mechanism.

```
variable "ami_id" {
  description = "AMI ID used by EC2"
  type        = string
}
```

## Default Values

```
variable "instance_count" {
  type    = number
  default = 1
}
```

## Sensitive Variables

Use `sensitive = true` to mark values as sensitive in Terraform's normal CLI output.

```
variable "database_password" {
  type      = string
  sensitive = true
}
```

Important: marking a value sensitive does not encrypt it in the Terraform state file. Protect the state and use secure secret-management practices.

## Validation Rules

Use `validation` to restrict accepted input values.

```
variable "environment" {
  type        = string
  description = "Deployment environment"

  validation {
    condition = contains(
      ["dev", "staging", "prod"],
      var.environment
    )

    error_message = "Environment must be dev, staging, or prod."
  }
}
```

The `condition` must evaluate to true for a valid input.

## Variable Files

`terraform.tfvars`:

```
instance_count = 3
instance_type  = "t3.micro"
ami_id         = "ami-example"
```

Terraform automatically loads files named:

- `terraform.tfvars`
    
- `terraform.tfvars.json`
    
- `*.auto.tfvars`
    
- `*.auto.tfvars.json`
    

Other variable files can be supplied explicitly:

```
terraform plan -var-file="dev.tfvars"
```

You can also provide a variable directly:

```
terraform plan -var="instance_count=3"
```

Environment variables can use the `TF_VAR_` prefix:

```
export TF_VAR_instance_count=3
```

---

# References and Expressions

References allow Terraform configurations to use values from other objects.

## Input Variable Reference

Syntax:

```
var.variable_name
```

Example:

```
instance_type = var.instance_type
```

## Local Value Reference

Syntax:

```
local.local_name
```

Example:

```
locals {
  environment_name = "dev"
}

resource "aws_instance" "web_server" {
  tags = {
    Environment = local.environment_name
  }
}
```

## Resource Attribute Reference

Syntax:

```
resource_type.resource_name.attribute
```

Example:

```
resource "aws_vpc" "main" {
  cidr_block = "10.0.0.0/16"
}

output "vpc_id" {
  value = aws_vpc.main.id
}
```

The reference creates an implicit dependency when Terraform can identify one.

## Data Source Reference

Syntax:

```
data.data_source_type.data_source_name.attribute
```

Example:

```
data "aws_vpc" "existing" {
  id = var.vpc_id
}

output "vpc_cidr" {
  value = data.aws_vpc.existing.cidr_block
}
```

A Data Source reads information about an existing object rather than declaring a new managed resource.

## Module Output Reference

Syntax:

```
module.module_name.output_name
```

Example:

```
output "network_id" {
  value = module.network.vpc_id
}
```

## Indexing

Access a list or tuple element:

```
var.availability_zones[0]
```

Access a map value:

```
var.common_tags["Environment"]
```

Access a resource created using `count`:

```
aws_instance.web_server[0].id
```

## Splat Expressions

Splat expressions retrieve an attribute from every element of a collection.

Syntax:

```
resource_type.resource_name[*].attribute
```

Example:

```
output "instance_ids" {
  value = aws_instance.web_server[*].id
}
```

Another example:

```
output "private_ips" {
  value = aws_instance.web_server[*].private_ip
}
```

Splat expressions are commonly used with resources created using `count`.

---

# String Interpolation and Templates

## Basic String

```
name = "web-server"
```

## String Interpolation

Syntax:

```
"${expression}"
```

Example:

```
locals {
  environment = "dev"
  application = "web-server"

  resource_name = "${local.environment}-${local.application}"
}
```

Result:

```
dev-web-server
```

## Interpolation with Variables

```
locals {
  instance_name = "${var.environment}-${var.application_name}"
}
```

## Interpolation with count.index

```
resource "aws_instance" "web_server" {
  count = 3

  tags = {
    Name = "web-server-${count.index + 1}"
  }
}
```

Results:

```
web-server-1
web-server-2
web-server-3
```

When the entire value is a single reference, prefer the reference directly:

```
name = local.instance_name
```

## Heredoc Strings

Heredocs are useful for multi-line text.

```
locals {
  startup_script = <<-EOF
    #!/bin/bash
    apt-get update
    apt-get install -y nginx
    systemctl enable nginx
    systemctl start nginx
  EOF
}
```

The `-` allows Terraform to remove common indentation from the content.

## Template Directives

Templates can contain conditional and iteration directives.

Conditional:

```
locals {
  startup_script = <<-EOF
    #!/bin/bash
    %{ if var.environment == "prod" ~}
    echo "Production server"
    %{ else ~}
    echo "Non-production server"
    %{ endif ~}
  EOF
}
```

Iteration:

```
locals {
  server_list = <<-EOF
    %{ for server in var.server_names ~}
    Server: ${server}
    %{ endfor ~}
  EOF
}
```

---

# Operators

Operators perform calculations, comparisons, and logical operations.

## Arithmetic Operators

|Operator|Meaning|Example|
|---|---|---|
|`+`|Addition|`5 + 2`|
|`-`|Subtraction|`5 - 2`|
|`*`|Multiplication|`5 * 2`|
|`/`|Division|`10 / 2`|
|`%`|Modulo|`5 % 2`|

Example:

```
locals {
  total_storage = var.volume_size * var.instance_count
}
```

## Comparison Operators

|Operator|Meaning|
|---|---|
|`==`|Equal|
|`!=`|Not equal|
|`>`|Greater than|
|`<`|Less than|
|`>=`|Greater than or equal|
|`<=`|Less than or equal|

Example:

```
var.instance_count > 1
```

Returns a Boolean.

## Logical Operators

| Operator | Meaning     |
| -------- | ----------- |
| `&&`     | Logical AND |
| \|\|     | Logical OR  |
| `!`      | Logical NOT |

Example:

```
var.environment == "prod" && var.enable_monitoring
```

Both conditions must be true.

Example:

```
var.environment == "dev" || var.environment == "staging"
```

At least one condition must be true.

Example:

```
!var.enable_monitoring
```

Returns the opposite Boolean value.

---

# Conditional Expressions

Conditional expressions choose between values based on a condition.

Syntax:

```
condition ? true_value : false_value
```

## Basic Example

```
locals {
  instance_size = var.environment == "prod" ? "t3.large" : "t3.micro"
}
```

If the environment is `prod`, the result is:

```
t3.large
```

Otherwise:

```
t3.micro
```

## Numeric Example

```
locals {
  storage_size = var.environment == "prod" ? 50 : 10
}
```

## Multiple Conditions

Nested conditional expressions:

```
locals {
  environment_storage_size = (
    var.environment == "prod" ? 50 :
    var.environment == "staging" ? 20 :
    10
  )
}
```

Results:

|Environment|Storage|
|---|---|
|dev|10|
|staging|20|
|prod|50|

Read it as:

1. If environment is prod, return 50.
2. Otherwise, if environment is staging, return 20.
3. Otherwise, return 10.
    

## Conditional Resource Creation

```
resource "aws_instance" "monitoring_server" {
  count = var.enable_monitoring ? 1 : 0

  ami           = var.ami_id
  instance_type = "t3.micro"
}
```

When monitoring is enabled, one instance is created.

When disabled, zero instances are created.

Important: changing a resource's `count` can change its resource addresses and may result in resource changes or destruction.

---

# Functions

Terraform provides built-in functions for manipulating strings, numbers, collections, and values.

## String Functions

### upper()

Converts text to uppercase.

```
upper("terraform")
```

Result:

```
TERRAFORM
```

### lower()

```
lower("DEVOPS")
```

Result:

```
devops
```

### title()

```
title("web server")
```

Result:

```
Web Server
```

### replace()

```
replace("web-server", "-", "_")
```

Result:

```
web_server
```

### substr()

```
substr("terraform", 0, 4)
```

Result:

```
terr
```

### format()

Formats a string.

```
format("web-server-%d", 1)
```

Result:

```
web-server-1
```

### join()

Joins a list of strings.

```
join("-", ["dev", "web", "server"])
```

Result:

```
dev-web-server
```

### split()

Splits a string into a list.

```
split("-", "dev-web-server")
```

Result:

```
[
  "dev",
  "web",
  "server"
]
```

## Numeric Functions

### max()

```
max(10, 20, 30)
```

Result: `30`

### min()

```
min(10, 20, 30)
```

Result: `10`

### ceil()

Rounds up.

```
ceil(10.2)
```

Result: `11`

### floor()

Rounds down.

```
floor(10.8)
```

Result: `10`

### abs()

Returns the absolute value.

```
abs(-10)
```

Result: `10`

## Collection Functions

### length()

Returns the number of elements.

```
length(["a", "b", "c"])
```

Result: `3`

### merge()

Combines maps or objects.

```
merge(
  {
    Environment = "dev"
    Team        = "devops"
  },
  {
    Environment = "prod"
    ManagedBy   = "Terraform"
  }
)
```

Result:

```
{
  Environment = "prod"
  Team        = "devops"
  ManagedBy   = "Terraform"
}
```

When keys are duplicated, the value from the later argument wins.

### concat()

Combines lists.

```
concat(
  ["a", "b"],
  ["c", "d"]
)
```

Result:

```
["a", "b", "c", "d"]
```

### flatten()

Flattens nested lists.

```
flatten([
  ["a", "b"],
  ["c", "d"]
])
```

Result:

```
["a", "b", "c", "d"]
```

### distinct()

Removes duplicate elements.

```
distinct(["a", "b", "a"])
```

Result:

```
["a", "b"]
```

### sort()

Sorts a list of strings.

```
sort(["c", "a", "b"])
```

Result:

```
["a", "b", "c"]
```

### reverse()

Reverses a list.

```
reverse(["a", "b", "c"])
```

Result:

```
["c", "b", "a"]
```

### contains()

Checks whether a collection contains a value.

```
contains(["dev", "staging", "prod"], "prod")
```

Result: `true`

### keys()

Returns map keys.

```
keys({
  Environment = "dev"
  Team        = "devops"
})
```

Result:

```
["Environment", "Team"]
```

### values()

Returns map values.

```
values({
  Environment = "dev"
  Team        = "devops"
})
```

Result:

```
["dev", "devops"]
```

### lookup()

Looks up a value in a map and optionally returns a fallback.

```
lookup(
  var.common_tags,
  "Environment",
  "unknown"
)
```

If the key exists, its value is returned. Otherwise, `unknown` is returned.

### zipmap()

Creates a map from two lists.

```
zipmap(
  ["Environment", "Team"],
  ["dev", "devops"]
)
```

Result:

```
{
  Environment = "dev"
  Team        = "devops"
}
```

### tolist(), toset(), tomap()

Convert values to collection types:

```
tolist(["a", "b"])
toset(["a", "b", "a"])
tomap({ Environment = "dev" })
```

### one()

Returns the only element in a collection, or null if the collection is empty. It errors if there is more than one element.

```
one(["subnet-123"])
```

Result:

```
subnet-123
```

## Type Conversion Functions

```
tostring(100)
tonumber("100")
tobool("true")
tolist(["a", "b"])
toset(["a", "b"])
tomap({ Environment = "dev" })
```

Use explicit conversions when a value must be converted to a specific type.

## Encoding Functions

### jsonencode()

Converts a Terraform value to JSON.

```
jsonencode({
  environment = "dev"
  enabled     = true
})
```

### jsondecode()

Converts JSON text into a Terraform value.

```
jsondecode("{\"environment\":\"dev\"}")
```

### base64encode()

Encodes text using Base64.

```
base64encode("hello")
```

### base64decode()

Decodes Base64 text.

```
base64decode("aGVsbG8=")
```

## File Functions

### file()

Reads an existing file as text.

```
file("${path.module}/user_data.sh")
```

### fileexists()

Checks whether a file exists.

```
fileexists("${path.module}/user_data.sh")
```

### templatefile()

Renders a template file using supplied variables.

```
templatefile(
  "${path.module}/user_data.tpl",
  {
    environment = var.environment
  }
)
```

Terraform functions that read files generally operate on files that exist before Terraform performs the operation; they are not a mechanism for reading files created later during the same apply.

## Useful General Functions

### coalesce()

Returns the first non-null, non-empty string argument.

```
coalesce(null, "", "dev")
```

Result:

```
dev
```

### try()

Returns the first expression that does not produce an error.

```
try(var.server_config.instance_type, "t3.micro")
```

### can()

Returns whether an expression can be evaluated without an error.

```
can(regex("^ami-", var.ami_id))
```

### lookup() versus try()

Use `lookup()` for map-key fallback.

Use `try()` when accessing an expression that may fail, such as an optional nested attribute.

---

# Local Values

Locals define reusable expressions within a module.

Syntax:

```
locals {
  local_name = expression
}
```

Example:

```
locals {
  instance_name_prefix = "${var.environment}-${var.application_name}"

  all_resource_tags = merge(
    var.common_tags,
    {
      Environment = var.environment
      ManagedBy   = "Terraform"
      Team        = var.team_name
    }
  )
}
```

Reference:

```
local.instance_name_prefix
local.all_resource_tags
```

Multiple local values can be declared inside one `locals` block.

You can also declare more than one `locals` block in a module, although grouping related locals is usually easier to maintain.

Locals are not input variables and cannot be overridden directly using `-var`.

---

# Meta-Arguments

Meta-arguments control how Terraform manages resources and modules.

## count

Creates multiple instances of a resource or module.

```
resource "aws_instance" "web_server" {
  count = var.instance_count

  ami           = var.ami_id
  instance_type = var.instance_type
}
```

Access:

```
aws_instance.web_server[0].id
```

All IDs:

```
aws_instance.web_server[*].id
```

The `count.index` value identifies the current instance, starting from zero.

```
tags = {
  Name = "web-server-${count.index + 1}"
}
```

## for_each

Creates instances from a map or set of strings.

Example using a map:

```
variable "servers" {
  type = map(string)

  default = {
    web = "t3.micro"
    app = "t3.small"
    db  = "t3.medium"
  }
}

resource "aws_instance" "servers" {
  for_each = var.servers

  ami           = var.ami_id
  instance_type = each.value

  tags = {
    Name = each.key
  }
}
```

References:

```
aws_instance.servers["web"].id
aws_instance.servers["app"].id
```

`each.key` represents the map key.

`each.value` represents the corresponding value.

## count versus for_each

|Feature|count|for_each|
|---|---|---|
|Input|Number|Map or set|
|Instance address|Numeric index|Key|
|Access|`[0]`|`["web"]`|
|Best use|Similar repeated resources|Distinct named resources|

Use `for_each` when instances have stable identities.

Use `count` when the requirement is simply to create a number of similar resources.

## provider

Selects a provider configuration.

```
provider "aws" {
  region = "eu-central-1"
}
```

For multiple provider configurations:

```
provider "aws" {
  region = "eu-central-1"
}

provider "aws" {
  alias  = "secondary"
  region = "us-east-1"
}
```

A resource can select the aliased provider:

```
resource "aws_s3_bucket" "secondary" {
  provider = aws.secondary

  bucket = "example-secondary-bucket"
}
```

## depends_on

Creates an explicit dependency.

```
resource "aws_instance" "web_server" {
  ami           = var.ami_id
  instance_type = var.instance_type

  depends_on = [
    aws_security_group.web
  ]
}
```

Prefer implicit dependencies through resource references whenever possible.

Use `depends_on` when a real dependency exists but Terraform cannot infer it from an expression.

## lifecycle

Controls resource lifecycle behavior.

### create_before_destroy

```
lifecycle {
  create_before_destroy = true
}
```

Terraform attempts to create a replacement before destroying the existing resource.

This is useful when downtime must be minimized, provided the provider and infrastructure constraints allow it.

### prevent_destroy

```
lifecycle {
  prevent_destroy = true
}
```

Prevents Terraform from planning destruction while the lifecycle rule remains in the configuration.

It is not a substitute for backups or state protection.

### ignore_changes

```
lifecycle {
  ignore_changes = [
    tags["LastUpdated"]
  ]
}
```

Ignores changes to selected attributes during normal planning.

Use it carefully because Terraform will no longer reconcile those selected changes.

### replace_triggered_by

```
lifecycle {
  replace_triggered_by = [
    aws_security_group.web
  ]
}
```

Requests replacement when the referenced managed resource or resource instance changes.

---

# for Expressions

For expressions transform collections into new collections.

## List Transformation

Syntax:

```
[for item in collection : expression]
```

Example:

```
locals {
  upper_names = [
    for name in ["web", "app", "db"] :
    upper(name)
  ]
}
```

Result:

```
["WEB", "APP", "DB"]
```

## Map Transformation

Syntax:

```
{
  for key, value in map :
  new_key => new_value
}
```

Example:

```
locals {
  upper_tags = {
    for key, value in var.common_tags :
    key => upper(value)
  }
}
```

## Filtering with for

Use `if` to filter elements.

```
locals {
  production_servers = [
    for server in var.server_names :
    server
    if startswith(server, "prod-")
  ]
}
```

Only matching elements are returned.

## Key and Value Iteration

```
locals {
  tag_descriptions = [
    for key, value in var.common_tags :
    "${key}=${value}"
  ]
}
```

## Object Construction

```
locals {
  server_metadata = {
    for name in ["web", "app", "db"] :
    name => {
      instance_name = name
      environment   = var.environment
    }
  }
}
```

## Grouping Mode

A `for` expression can group values that produce duplicate keys by using `...`.

```
locals {
  grouped_servers = {
    for server in var.server_names :
    split("-", server)[0] => server...
  }
}
```

This groups names by their first segment.

---

# Dynamic Blocks

Dynamic blocks generate repeated nested blocks.

Use them when a resource has repeatable nested blocks and the number of blocks depends on input data.

Example:

```
variable "ingress_rules" {
  type = list(object({
    port        = number
    protocol    = string
    cidr_blocks = list(string)
  }))
}

resource "aws_security_group" "web" {
  name = "web-security-group"

  dynamic "ingress" {
    for_each = var.ingress_rules

    content {
      from_port   = ingress.value.port
      to_port     = ingress.value.port
      protocol    = ingress.value.protocol
      cidr_blocks = ingress.value.cidr_blocks
    }
  }
}
```

The dynamic block contains:

|Component|Purpose|
|---|---|
|`dynamic "ingress"`|Name of generated nested block|
|`for_each`|Collection to iterate over|
|`content`|Contents of each generated block|
|`ingress.value`|Current collection element|

You can also define an iterator name explicitly:

```
dynamic "ingress" {
  for_each = var.ingress_rules
  iterator = rule

  content {
    from_port = rule.value.port
    to_port   = rule.value.port
    protocol  = rule.value.protocol
  }
}
```

Dynamic blocks generate nested configuration blocks; they do not create standalone Terraform resources.

---

# Data Sources

Data sources retrieve information about existing infrastructure.

Syntax:

```
data "data_source_type" "local_name" {
  argument = value
}
```

Example: retrieve an existing VPC.

```
data "aws_vpc" "main" {
  id = var.vpc_id
}
```

Access its attributes:

```
data.aws_vpc.main.id
data.aws_vpc.main.cidr_block
data.aws_vpc.main.tags
```

Example: retrieve subnets in a VPC.

```
data "aws_subnets" "available" {
  filter {
    name   = "vpc-id"
    values = [data.aws_vpc.main.id]
  }
}
```

`aws_subnets` returns subnet IDs.

To retrieve detailed metadata for each subnet, use the `aws_subnet` data source.

```
data "aws_subnet" "details" {
  for_each = toset(data.aws_subnets.available.ids)

  id = each.value
}
```

Access:

```
data.aws_subnet.details["subnet-example"].cidr_block
```

Data sources are read-only from Terraform's perspective.

---

# Modules

Modules package reusable Terraform configurations.

The root configuration is itself a module.

## Calling a Module

```
module "web_server" {
  source = "./modules/ec2"

  ami_id        = var.ami_id
  instance_type = var.instance_type
}
```

## Module Inputs

Inside `modules/ec2/variables.tf`:

```
variable "ami_id" {
  type = string
}

variable "instance_type" {
  type = string
}
```

## Module Outputs

Inside `modules/ec2/outputs.tf`:

```
output "instance_id" {
  value = aws_instance.web_server.id
}
```

## Reading Module Outputs

In the root module:

```
output "web_server_id" {
  value = module.web_server.instance_id
}
```

## Module Sources

Local module:

```
source = "./modules/ec2"
```

Registry module:

```
source  = "terraform-aws-modules/vpc/aws"
version = "x.y.z"
```

Git module:

```
source = "git::https://github.com/example/terraform-modules.git//modules/ec2"
```

Always review external modules and pin versions appropriately.

---

# Outputs

Outputs expose values from a module.

Syntax:

```
output "output_name" {
  description = "Description"
  value       = expression
}
```

Example:

```
output "instance_ids" {
  description = "IDs of all EC2 instances"
  value       = aws_instance.web_server[*].id
}
```

Private IP addresses:

```
output "private_ips" {
  description = "Private IP addresses"
  value       = aws_instance.web_server[*].private_ip
}
```

Sensitive output:

```
output "database_password" {
  value     = var.database_password
  sensitive = true
}
```

Show outputs:

```
terraform output
```

Show one output:

```
terraform output instance_ids
```

Show JSON:

```
terraform output -json
```

Sensitive values can still be present in state.

---

# Terraform and Provider Version Constraints

## Terraform Version

```
terraform {
  required_version = ">= 1.10.0"
}
```

This defines compatible Terraform CLI versions.

## Required Providers

```
terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
  }
}
```

## Version Constraint Operators

|Operator|Meaning|
|---|---|
|`=`|Exact version|
|`!=`|Exclude version|
|`>`|Greater than|
|`>=`|Greater than or equal|
|`<`|Less than|
|`<=`|Less than or equal|
|`~>`|Pessimistic constraint|

Examples:

```
version = "= 6.75.0"
version = ">= 6.0.0"
version = "~> 6.0"
version = "~> 6.75.0"
```

The `~>` operator allows compatible updates according to the specified version precision.

## Provider Configuration

```
provider "aws" {
  region = "eu-central-1"
}
```

Provider configuration controls where and how the provider operates.

The AWS `region` belongs in the provider configuration, not as a normal argument inside `aws_instance`.

---

# Backend Configuration

Backends determine where Terraform stores its state.

Example:

```
terraform {
  backend "s3" {
    bucket       = "example-terraform-state"
    key          = "dev/terraform.tfstate"
    region       = "eu-central-1"
    encrypt      = true
    use_lockfile = true
  }
}
```

Backend configuration is special:

- It cannot reference normal Terraform input variables.
    
- It cannot reference local values.
    
- It is initialized through `terraform init`.
    
- Backend changes may require migration or reconfiguration.
    

Useful commands:

```
terraform init
terraform init -reconfigure
terraform init -migrate-state
```

Use `-migrate-state` only when you intentionally want to migrate an existing state.

---

# Provisioners

Provisioners execute commands or scripts during resource creation or destruction.

Example:

```
resource "aws_instance" "web_server" {
  ami           = var.ami_id
  instance_type = var.instance_type

  provisioner "local-exec" {
    command = "echo Instance created"
  }
}
```

Remote execution example:

```
provisioner "remote-exec" {
  inline = [
    "sudo apt-get update",
    "sudo apt-get install -y nginx"
  ]
}
```

Provisioners are generally a last resort.

Prefer:

- Cloud-init or EC2 user data.
    
- Configuration management tools.
    
- Image building.
    
- Dedicated deployment pipelines.
    

Provisioners can make infrastructure behavior less predictable and harder to recover.

---

# Import, Moved, Removed, and Check Blocks

These constructs help manage resources and state transitions.

## Import Block

Import an existing AWS resource into Terraform management.

```
import {
  to = aws_s3_bucket.example
  id = "existing-bucket-name"
}
```

The resource configuration must also exist.

Example:

```
resource "aws_s3_bucket" "example" {
  bucket = "existing-bucket-name"
}
```

## Moved Block

Rename or move a resource address without treating it as an unrelated new object.

```
moved {
  from = aws_instance.old_name
  to   = aws_instance.new_name
}
```

This is particularly useful during refactoring.

## Removed Block

A removed block can remove an object from Terraform management without destroying the real infrastructure, depending on the configuration.

```
removed {
  from = aws_instance.old_server

  lifecycle {
    destroy = false
  }
}
```

Use it carefully when intentionally relinquishing Terraform management.

## Check Block

A check block declares an assertion that Terraform evaluates.

```
check "instance_count_valid" {
  assert {
    condition     = var.instance_count > 0
    error_message = "At least one instance is required."
  }
}
```

For mandatory input restrictions, variable validation is often more appropriate.

---

# Terraform Built-in Paths

Terraform provides special path references.

|Reference|Meaning|
|---|---|
|`path.module`|Current module directory|
|`path.root`|Root module directory|
|`path.cwd`|Current working directory|
|`terraform.workspace`|Current workspace name|

Example:

```
locals {
  startup_script_path = "${path.module}/user_data.sh"
}
```

Read the file:

```
user_data = file(local.startup_script_path)
```

---

# Workspaces

Workspaces allow multiple state instances for the same configuration.

Commands:

```
terraform workspace list
terraform workspace show
terraform workspace new dev
terraform workspace select dev
terraform workspace delete dev
```

Reference the active workspace:

```
locals {
  environment = terraform.workspace
}
```

Workspaces are useful for some environment-separation workflows, but they are not a replacement for proper isolation of production infrastructure and state.

---

# Terraform CLI Commands

## Initialize

```
terraform init
```

Initializes the working directory and downloads required providers and modules.

## Format

```
terraform fmt
terraform fmt -recursive
```

Formats Terraform files.

## Validate

```
terraform validate
```

Checks configuration syntax and internal consistency.

## Plan

```
terraform plan
```

Shows proposed infrastructure changes.

Save a plan:

```
terraform plan -out=terraform.tfplan
```

Create a readable copy:

```
terraform show -no-color terraform.tfplan > terraform-plan.txt
```

Treat saved binary plans as potentially sensitive.

## Apply

```
terraform apply
```

Applies the proposed infrastructure changes.

Apply a previously saved plan:

```
terraform apply terraform.tfplan
```

## Destroy

```
terraform destroy
```

Destroys managed resources.

Do not run this unless destruction is explicitly intended and the plan has been reviewed.

## Show State

```
terraform state list
terraform state show aws_instance.web_server
terraform show
```

## Providers

```
terraform providers
```

Displays provider requirements and configurations.

## Graph

```
terraform graph
```

Generates a dependency graph in DOT format.

---

# Common Terraform Patterns

## Common Tags

```
variable "common_tags" {
  type = map(string)

  default = {
    Project = "terraform-lab"
    Team    = "devops"
  }
}

variable "environment" {
  type    = string
  default = "dev"
}

variable "managed_by" {
  type    = string
  default = "Terraform"
}

locals {
  all_resource_tags = merge(
    var.common_tags,
    {
      Environment = var.environment
      ManagedBy   = var.managed_by
    }
  )
}
```

## Unique Names with count

```
resource "aws_instance" "web_server" {
  count = var.instance_count

  ami           = var.ami_id
  instance_type = var.instance_type

  tags = merge(
    local.all_resource_tags,
    {
      Name = "${var.environment}-web-server-${count.index + 1}"
    }
  )
}
```

## Environment-Based Configuration

```
locals {
  environment_storage_size = (
    var.environment == "prod" ? 50 :
    var.environment == "staging" ? 20 :
    10
  )
}
```

Use it:

```
root_block_device {
  volume_size = local.environment_storage_size
  volume_type = "gp3"
}
```

## Optional Configuration

```
variable "public_ip_enabled" {
  type    = bool
  default = false
}

resource "aws_instance" "web_server" {
  ami                         = var.ami_id
  instance_type               = var.instance_type
  associate_public_ip_address = var.public_ip_enabled
}
```

## Creating a Resource Only When Enabled

```
resource "aws_instance" "monitoring" {
  count = var.enable_monitoring ? 1 : 0

  ami           = var.ami_id
  instance_type = "t3.micro"
}
```

## Distribute Instances Across Subnets

```
resource "aws_instance" "web_server" {
  count = var.instance_count

  ami           = var.ami_id
  instance_type = var.instance_type

  subnet_id = data.aws_subnets.available.ids[
    count.index % length(data.aws_subnets.available.ids)
  ]
}
```

This is a simple round-robin distribution pattern. In a real configuration, ensure the subnet collection is non-empty and filtered to the intended subnet class.

---

# Important Terraform Best Practices

1. Use meaningful resource and variable names.
    
2. Prefer `snake_case` for Terraform identifiers.
    
3. Define explicit variable types.
    
4. Add descriptions to input variables and outputs.
    
5. Use `locals` for reusable computed values.
    
6. Use `for_each` when resources have stable identities.
    
7. Use `count` for simple numeric repetition.
    
8. Avoid unnecessary `depends_on`.
    
9. Avoid provisioners when a declarative alternative exists.
    
10. Pin provider versions appropriately.
    
11. Protect Terraform state and plan files.
    
12. Never commit secrets or state files to Git.
    
13. Run `terraform fmt` and `terraform validate`.
    
14. Always inspect `terraform plan` before applying.
    
15. Avoid using `timestamp()` in persistent resource tags unless you explicitly intend frequent changes.
    
16. Keep independent environments and labs isolated through appropriate state management.
    

---

# Recommended Learning Order

Do not try to memorize all Terraform syntax at once.

Study and practice in this order:

|Stage|Topics|
|---|---|
|1|Blocks, arguments, comments, data types|
|2|Variables, defaults, type constraints|
|3|References, indexing, splat expressions|
|4|Locals, interpolation, string templates|
|5|Operators and conditional expressions|
|6|Built-in functions|
|7|Resources, Data Sources, Outputs|
|8|count and for_each|
|9|for expressions and dynamic blocks|
|10|Lifecycle and dependencies|
|11|Modules|
|12|Backends, workspaces, state|
|13|Import, moved, removed, and check blocks|

## Official Documentation

- Terraform Language: [https://developer.hashicorp.com/terraform/language](https://developer.hashicorp.com/terraform/language)
    
- Configuration Syntax: [https://developer.hashicorp.com/terraform/language/syntax/configuration](https://developer.hashicorp.com/terraform/language/syntax/configuration)
    
- Types and Values: [https://developer.hashicorp.com/terraform/language/expressions/types](https://developer.hashicorp.com/terraform/language/expressions/types)
    
- Expressions: [https://developer.hashicorp.com/terraform/language/expressions](https://developer.hashicorp.com/terraform/language/expressions)
    
- Functions: [https://developer.hashicorp.com/terraform/language/functions](https://developer.hashicorp.com/terraform/language/functions)
    
- Meta-Arguments: [https://developer.hashicorp.com/terraform/language/meta-arguments](https://developer.hashicorp.com/terraform/language/meta-arguments)
    
- Variables: [https://developer.hashicorp.com/terraform/language/values/variables](https://developer.hashicorp.com/terraform/language/values/variables)
    
- Locals: [https://developer.hashicorp.com/terraform/language/values/locals](https://developer.hashicorp.com/terraform/language/values/locals)
    
- Resources: [https://developer.hashicorp.com/terraform/language/resources](https://developer.hashicorp.com/terraform/language/resources)
    
- Data Sources: [https://developer.hashicorp.com/terraform/language/data-sources](https://developer.hashicorp.com/terraform/language/data-sources)
    
- Modules: [https://developer.hashicorp.com/terraform/language/modules](https://developer.hashicorp.com/terraform/language/modules)
    
- State: [https://developer.hashicorp.com/terraform/language/state](https://developer.hashicorp.com/terraform/language/state)
    

**Learning rule:** Understand the syntax, inspect examples, modify examples, then write a configuration from a requirement without looking at the solution.