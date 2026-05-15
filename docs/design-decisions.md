# Design Decisions

## Why Amazon Kinesis Data Streams?

Kinesis is used for real-time ingestion because the system needs to capture payment events continuously instead of waiting for hourly batch jobs. It provides buffering, ordering within shards, and support for multiple downstream consumers.

## Why AWS Lambda?

Lambda is used for lightweight validation, masking, and metadata enrichment. This keeps basic event hygiene close to ingestion before events move into the scoring layer.

## Why Amazon Managed Service for Apache Flink?

Flink is used for real-time stream processing. It is a strong fit for windowing, stateful processing, joins, anomaly detection patterns, and low-latency stream logic.

## Why DynamoDB as a Feature Store?

DynamoDB is used as a low-latency key-value lookup store for user and device risk history. Fraud scoring often needs fast access to features such as recent declines, new devices, and suspicious behavior patterns.

## Why SageMaker Real-Time Endpoint?

SageMaker represents the machine learning inference layer. A real-time endpoint can return fraud predictions quickly enough to support pre-settlement decisions.

## Why EventBridge?

EventBridge is used to route decisions into different downstream workflows. It helps separate decision logic from action logic.

## Why SQS?

SQS decouples downstream action services. The fraud scoring system should not fail just because an analyst alerting service or blocking service is temporarily slow. SQS provides buffering, retries, and resilience.

## Why S3 Data Lake Zones?

S3 stores data in raw, scored, and audit zones. This preserves original events, fraud scoring outputs, and traceability records for analytics, compliance, and model retraining.

## Why Glue Data Catalog?

Glue catalogs the S3 data so it can be queried by services like Athena and Redshift Spectrum.

## Why IAM, KMS, CloudTrail, and CloudWatch?

These services address compliance and operations concerns: role-based access, encryption, audit trails, logs, metrics, and alarms.

## Tradeoffs

- This design is more complex than a simple batch pipeline.
- Real-time systems require stronger monitoring and failure handling.
- ML inference adds operational responsibility around model quality and drift.
- SQS adds an extra component, but improves reliability and decoupling.
- A full production implementation would need stricter schema management, dead-letter queues, replay procedures, and formal data governance policies.
