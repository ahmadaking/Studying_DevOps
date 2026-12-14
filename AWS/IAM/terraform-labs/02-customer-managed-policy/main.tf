# Retrieve the existing developers IAM group.
# This group is managed by Lab 01.
data "aws_iam_group" "developers" {
  group_name = var.iam_group_name
}

# Define a least-privilege policy document.
data "aws_iam_policy_document" "developers_s3_read" {

  # Allow listing only the designated S3 prefix.
  statement {
    sid    = "AllowListSpecificPrefix"
    effect = "Allow"

    actions = [
      "s3:ListBucket"
    ]

    resources = [
      "arn:aws:s3:::${var.bucket_name}"
    ]

    condition {
      test     = "StringLike"
      variable = "s3:prefix"

      values = [
        var.allowed_prefix,
        "${var.allowed_prefix}*"
      ]
    }
  }

  # Allow reading objects only inside the designated prefix.
  statement {
    sid    = "AllowReadObjectsInSpecificPrefix"
    effect = "Allow"

    actions = [
      "s3:GetObject"
    ]

    resources = [
      "arn:aws:s3:::${var.bucket_name}/${var.allowed_prefix}*"
    ]
  }
}

# Create a customer-managed IAM policy.
resource "aws_iam_policy" "developers_s3_read" {
  name        = "developers-s3-iam-lab-02-read-only"
  description = "Allow developers to list and read objects only within the iam-lab-02 S3 prefix."

  policy = data.aws_iam_policy_document.developers_s3_read.json

  tags = {
    Environment = "Development"
    Team        = "Engineering"
    Access      = "S3-Prefix-ReadOnly"
  }
}

# Attach the custom policy to the existing developers group.
resource "aws_iam_group_policy_attachment" "developers_s3_read" {
  group      = data.aws_iam_group.developers.group_name
  policy_arn = aws_iam_policy.developers_s3_read.arn
}