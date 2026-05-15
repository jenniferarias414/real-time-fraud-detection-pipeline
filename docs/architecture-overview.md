# Architecture Overview

## Issue / Current State

ABC FinTech currently uses hourly batch Spark jobs to score transactions for fraud. This means suspicious activity may not be detected until after authorization, creating financial loss, operational workload, and compliance risk.

## Objective / Future State

The goal is to design a low-latency streaming fraud detection pipeline that can ingest payment events, score risk in near real time, route suspicious transactions, and store raw/scored/audit data for analytics and regulatory traceability.

## Proposed End-to-End Flow

```text
Sources
→ API Gateway
→ Kinesis Data Streams
→ Lambda validation and masking
→ Flink stream processing
→ DynamoDB feature lookup
→ SageMaker real-time inference
→ EventBridge decision routing
→ SQS queues and SNS alerts
→ S3 data lake zones
→ Glue Catalog
→ Athena, Redshift, and QuickSight
```

## Main Architecture Layers

### 1. Sources

The system receives transaction events from POS systems, payment APIs, mobile applications, e-commerce merchants, and partner APIs.

### 2. Streaming Ingestion

Amazon API Gateway provides an entry point for events. Amazon Kinesis Data Streams captures events at scale and buffers them for downstream processing.

### 3. Validation and Fraud Scoring

AWS Lambda validates incoming events, masks sensitive fields, and adds metadata. Amazon Managed Service for Apache Flink represents real-time stream processing. DynamoDB stores low-latency risk features, and SageMaker represents real-time fraud model inference.

### 4. Decision and Action Layer

Amazon EventBridge routes decisions. SQS queues decouple blocking and manual review workflows. SNS notifies fraud analysts.

### 5. Data Lake, Governance, and Compliance

Amazon S3 stores raw, scored, and audit events. Glue catalogs the data. IAM, KMS, CloudTrail, and CloudWatch support access control, encryption, auditability, and monitoring.

### 6. Analytics and Operations

Athena and Redshift support querying and analytics. QuickSight supports dashboards. Terraform and CI/CD support repeatable infrastructure deployment.
