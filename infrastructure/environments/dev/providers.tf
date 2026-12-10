provider "aws" {
  region = var.aws_region

  allowed_account_ids = [
    var.aws_account_id
  ]

  default_tags {
    tags = {
      Project     = "aws-intelligent-finops-platform"
      Environment = "dev"
      ManagedBy   = "Terraform"
      Owner       = "Ashish"
    }
  }
}
