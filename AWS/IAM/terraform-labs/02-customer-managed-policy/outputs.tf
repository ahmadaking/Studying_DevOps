output "iam_group_name" {
  description = "Existing IAM group receiving the custom policy."
  value       = data.aws_iam_group.developers.group_name
}

output "custom_policy_name" {
  description = "Name of the created customer-managed IAM policy."
  value       = aws_iam_policy.developers_s3_read.name
}

output "custom_policy_arn" {
  description = "ARN of the created customer-managed IAM policy."
  value       = aws_iam_policy.developers_s3_read.arn
}

output "allowed_s3_bucket" {
  description = "S3 bucket used by the policy."
  value       = var.bucket_name
}

output "allowed_s3_prefix" {
  description = "Only this prefix is authorized for listing and reading."
  value       = var.allowed_prefix
}