provider "aws" {
  region  = var.aws_region
  profile = "aws-dev"

  default_tags {
    tags = {
      Project   = "AWS-IAM-Portfolio"
      Lab       = "02-customer-managed-policy"
      ManagedBy = "Terraform"
    }
  }
}