variable "aws_region" {
  description = "AWS region used for this lab."
  type        = string
  default     = "eu-central-1"
}

variable "bucket_name" {
  description = "Existing S3 bucket used for the IAM policy exercise."
  type        = string
  default     = "expert-devops-directive-tf-state-euc1"
}

variable "allowed_prefix" {
  description = "S3 prefix developers are allowed to read."
  type        = string
  default     = "iam-lab-02/"
}

variable "iam_group_name" {
  description = "Existing IAM group that receives the custom policy."
  type        = string
  default     = "developers"
}