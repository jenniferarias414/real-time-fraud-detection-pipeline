# Case Study: Real-Time Fraud Detection Pipeline for Digital Payments

## Executive Summary

ABC FinTech needed to modernize its fraud detection process from delayed hourly batch checks to a low-latency streaming architecture. The proposed solution uses AWS streaming, serverless, machine learning, event routing, and governed data lake services to detect suspicious transactions faster, route high-risk activity, and preserve audit-ready data.

## Business Problem

The current fraud detection process runs hourly, meaning suspicious transactions may not be identified until after authorization. This delay increases financial risk, creates more manual work for fraud operations, and makes real-time auditability difficult.

## Goals and Requirements

- Reduce fraud detection latency from approximately 60 minutes to under 5 seconds.
- Support automatic blocking or analyst review before settlement.
- Preserve lineage and traceability for compliance teams.
- Scale for transaction surges and future growth.
- Store raw and scored data in a unified data lake for analytics and model retraining.

## Proposed Solution

The solution uses a streaming-first AWS architecture. Transaction events enter through Amazon API Gateway and Amazon Kinesis Data Streams. AWS Lambda validates and masks sensitive data. Amazon Managed Service for Apache Flink performs real-time stream processing and calls DynamoDB for risk features and SageMaker for model inference. EventBridge routes decisions into allow, review, and block workflows. S3 stores raw, scored, and audit records for analytics and compliance.

## Architecture and Data Flow

![Architecture Diagram](../diagrams/architecture-diagram.png)

1. Payment events arrive from POS, mobile, e-commerce, payment API, and partner API sources.
2. API Gateway and Kinesis ingest events in near real time.
3. Lambda validates events, masks sensitive fields, and adds lineage metadata.
4. Flink enriches and scores events using DynamoDB features and SageMaker inference.
5. EventBridge routes fraud decisions.
6. SQS queues support blocking and review workflows.
7. S3 stores raw, scored, and audit data.
8. Glue, Athena, Redshift, and QuickSight support analytics and reporting.

## Tool and Service Choices

The architecture uses AWS-native services because they support scalability, managed operations, security integrations, and event-driven design. Kinesis and Flink support low-latency streaming. DynamoDB supports fast feature lookups. SageMaker supports ML inference. S3 and Glue support governed lake storage and analytics.

## Tradeoffs

This design is more operationally complex than hourly batch processing, but it reduces fraud detection latency and supports better auditability. The design also separates streaming ingestion from action handling so downstream failures do not break the scoring path.

## Risks and Limitations

- A production system would need stronger schema governance.
- Fraud models would need monitoring for drift and false positives.
- Sensitive data handling would require formal compliance review.
- The proof of concept uses simple scoring rules instead of a trained model.

## What I Built

I created a future-state AWS architecture, documentation, local Python proof of concept, Terraform skeleton, and case study to demonstrate how a batch fraud detection process could evolve into a real-time fraud monitoring pipeline.

## Skills Demonstrated

- Streaming architecture design
- Data lake architecture
- Event-driven system design
- Fraud scoring workflow modeling
- AWS service selection
- Terraform infrastructure planning
- Compliance-aware data pipeline design
