
# Create IAM users for the development team.
resource "aws_iam_user" "developers" {
  for_each = var.developer_users

  name = each.value

  tags = {
    Environment = "Development"
    Team        = "Engineering"
    Role        = "Developer"
  }
}

# Create the developers IAM group.
resource "aws_iam_group" "developers" {
  name = "developers"
}

# Add all created IAM users to the developers group.
resource "aws_iam_group_membership" "developers" {
  name = "developers-membership"

  users = [
    for user in aws_iam_user.developers : user.name
  ]

  group = aws_iam_group.developers.name
}

# Attach the AWS-managed ReadOnlyAccess policy to the group.
# resource "aws_iam_group_policy_attachment" "readonly" {
#   group      = aws_iam_group.developers.name
#   policy_arn = "arn:aws:iam::aws:policy/ReadOnlyAccess"
# }
