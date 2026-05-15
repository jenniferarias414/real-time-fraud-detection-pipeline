# Architecture Diagram

The polished presentation diagram is saved as:

```text
diagrams/architecture-diagram.png
```

The architecture shows the following flow:

```text
Sources
→ Amazon API Gateway
→ Amazon Kinesis Data Streams
→ AWS Lambda
→ Amazon Managed Service for Apache Flink
→ Amazon DynamoDB Feature Store
→ Amazon SageMaker Real-Time Endpoint
→ Amazon EventBridge
→ Amazon SQS / Amazon SNS / Fraud Blocking Service
→ Amazon S3 Raw, Scored, and Audit Zones
→ AWS Glue Data Catalog
→ Amazon Athena / Amazon Redshift / Amazon QuickSight
```
