variable "aws_region" {
  description = "AWS region for the demo infrastructure."
  type        = string
  default     = "us-east-1"
}

variable "project_name" {
  description = "Project name used in resource naming."
  type        = string
  default     = "fraud-detection"
}

variable "environment" {
  description = "Environment name for resource naming."
  type        = string
  default     = "dev"
}

variable "kinesis_shard_count" {
  description = "Number of shards for the Kinesis stream."
  type        = number
  default     = 1
}
