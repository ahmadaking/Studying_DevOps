
variable "aws_region" {
  description = "AWS region where the IAM resources will be managed."
  type        = string
  default     = "eu-central-1"

  validation {
    condition = contains(
      ["eu-central-1", "eu-west-3", "us-east-1"],
      var.aws_region
    )
    error_message = "The AWS region must be one of the approved regions."
  }
}

variable "developer_users" {
  description = "IAM usernames to be created and added to the developers group."
  type        = set(string)

  default = [
    "developer-ahmad",
    "developer-sami"
  ]

  validation {
    condition = (
      length(var.developer_users) > 0 &&
      alltrue([
        for username in var.developer_users :
        can(regex("^[A-Za-z0-9+=,.@_-]{1,64}$", username))
      ])
    )
    error_message = "Provide at least one valid IAM username. Each username must contain 1-64 valid IAM user name characters."
  }
}
