output "raw_zone_bucket" {
  value = aws_s3_bucket.raw_zone.bucket
}

output "scored_zone_bucket" {
  value = aws_s3_bucket.scored_zone.bucket
}

output "audit_zone_bucket" {
  value = aws_s3_bucket.audit_zone.bucket
}

output "kinesis_stream_name" {
  value = aws_kinesis_stream.transactions.name
}

output "block_queue_url" {
  value = aws_sqs_queue.block_queue.url
}

output "review_queue_url" {
  value = aws_sqs_queue.review_queue.url
}

output "fraud_alerts_topic_arn" {
  value = aws_sns_topic.fraud_alerts.arn
}
