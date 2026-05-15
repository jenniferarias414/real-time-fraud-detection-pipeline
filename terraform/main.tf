terraform {
  required_version = ">= 1.5.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = ">= 5.0"
    }
  }
}

provider "aws" {
  region = var.aws_region
}

locals {
  name_prefix = "${var.project_name}-${var.environment}"
}

# S3 buckets represent the governed data lake zones from the architecture.
resource "aws_s3_bucket" "raw_zone" {
  bucket = "${local.name_prefix}-raw-zone"
}

resource "aws_s3_bucket" "scored_zone" {
  bucket = "${local.name_prefix}-scored-zone"
}

resource "aws_s3_bucket" "audit_zone" {
  bucket = "${local.name_prefix}-audit-zone"
}

# Kinesis represents the real-time streaming ingestion layer.
resource "aws_kinesis_stream" "transactions" {
  name             = "${local.name_prefix}-transactions-stream"
  shard_count      = var.kinesis_shard_count
  retention_period = 24
}

# SQS queues decouple downstream actions from fraud scoring decisions.
resource "aws_sqs_queue" "block_queue" {
  name = "${local.name_prefix}-block-queue"
}

resource "aws_sqs_queue" "review_queue" {
  name = "${local.name_prefix}-review-queue"
}

# SNS represents analyst notification alerts.
resource "aws_sns_topic" "fraud_alerts" {
  name = "${local.name_prefix}-fraud-alerts"
}

# NOTE:
# A full production implementation would also include IAM policies, KMS encryption,
# CloudWatch alarms, EventBridge rules, Glue catalog resources, and deployment pipelines.
# They are documented in the architecture but intentionally kept lightweight here.
