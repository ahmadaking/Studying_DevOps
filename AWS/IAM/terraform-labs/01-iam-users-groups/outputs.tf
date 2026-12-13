output "developers_group_name" {
  description = "Name of the IAM group for developers."
  value       = aws_iam_group.developers.name
}

output "developer_usernames" {
  description = "IAM usernames created by this lab."
  value       = sort([
    for user in aws_iam_user.developers : user.name
  ])
}