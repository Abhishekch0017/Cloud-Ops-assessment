terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = "ap-south-1"
}


resource "aws_s3_bucket" "ops_logs" {
  bucket = "skynet-ops-audit-logs-demo"
}

output "bucket_name" {
  value = aws_s3_bucket.ops_logs.id
}