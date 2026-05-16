# Real-Time Fraud Detection Pipeline for Digital Payments

## Overview

This project designs and prototypes a real-time fraud detection pipeline for a fictional digital payments company, ABC FinTech. The company is moving away from hourly batch fraud checks and toward a low-latency streaming architecture that can score transactions, route suspicious activity, and preserve audit-ready lineage.

The project includes a future-state AWS architecture, a local Python proof of concept, Terraform infrastructure skeleton, architecture documentation, and a polished case study.

## Business Problem

ABC FinTech currently relies on hourly batch jobs to detect suspicious transactions after authorization. This creates several problems:

- Fraudulent transactions may go undetected for up to an hour.
- Fraud operations teams spend more time on manual reconciliation and after-the-fact blocking.
- Compliance and audit teams have limited real-time lineage and traceability.
- The existing on-prem batch ecosystem struggles with traffic spikes and future growth.

## Project Objective

Design a scalable, compliant, low-latency fraud monitoring architecture that can:

- Detect suspicious payment events in near real time.
- Support pre-settlement blocking or analyst review.
- Preserve raw, scored, and audit-ready data for traceability.
- Scale for transaction spikes and 3–5x future growth.
- Integrate with a governed data lake for analytics and model retraining.

## Proposed Solution

The proposed solution uses an AWS-native streaming architecture:

```text
Payment Sources
→ Amazon API Gateway
→ Amazon Kinesis Data Streams
→ AWS Lambda
→ Amazon Managed Service for Apache Flink
→ Amazon DynamoDB Feature Store
→ Amazon SageMaker Real-Time Endpoint
→ Amazon EventBridge
→ Amazon SQS / Amazon SNS / Blocking Service
→ Amazon S3 Data Lake
→ AWS Glue Data Catalog
→ Amazon Athena / Amazon Redshift / Amazon QuickSight
```

![Architecture Diagram](diagrams/architecture-diagram.png)

## Key Concepts Demonstrated

| Concept | How it appears in this project |
|---|---|
| Streaming ingestion | Kinesis captures payment events in near real time. |
| Event validation | Lambda validates JSON events and masks sensitive fields. |
| Stateful stream processing | Flink represents real-time processing, joins, windows, and anomaly detection. |
| Feature store | DynamoDB stores low-latency customer and device risk features. |
| ML inference | SageMaker represents real-time fraud model scoring. |
| Event-driven routing | EventBridge routes ALLOW, REVIEW, and BLOCK decisions. |
| Decoupled actions | SQS queues isolate downstream blocking and review workflows. |
| Governed data lake | S3 stores raw, scored, and audit data zones. |
| Catalog and analytics | Glue, Athena, Redshift, and QuickSight support reporting and analysis. |
| Compliance | IAM, KMS, CloudTrail, CloudWatch, masking, and audit records support governance. |

## Repository Structure

```text
real-time-fraud-detection-pipeline/
├── README.md
├── docs/
│   ├── architecture-overview.md
│   ├── design-decisions.md
│   ├── glossary.md
│   └── screenshot-checklist.md
├── diagrams/
│   └── architecture-diagram.png
├── data/
│   ├── sample/
│   │   └── transactions.jsonl
│   └── README.md
├── src/
│   ├── ingest.py
│   ├── score_transactions.py
│   ├── route_decisions.py
│   └── validate.py
├── terraform/
│   ├── main.tf
│   ├── variables.tf
│   ├── outputs.tf
│   └── README.md
├── case-study/
│   └── case-study.md
├── screenshots/
│   └── .gitkeep
├── requirements.txt
└── .gitignore
```

## Local Proof of Concept

The local Python demo simulates the core data flow:

```text
sample JSON transactions
→ validate required fields
→ mask sensitive data
→ enrich with lineage metadata
→ calculate a simple fraud score
→ route ALLOW / REVIEW / BLOCK decisions
→ write raw, scored, and audit output files
```

This is not a production fraud model. It is a small educational proof of concept that mirrors the responsibilities of the larger cloud architecture.

## How to Run Locally

From the project root:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/ingest.py
```

Expected output:

```text
Processed 5 valid transactions
Raw output: output/raw/raw_transactions.jsonl
Scored output: output/scored/scored_transactions.jsonl
Audit output: output/audit/fraud_decisions.jsonl
```

View the results:

```bash
cat output/scored/scored_transactions.jsonl
cat output/audit/fraud_decisions.jsonl
```

## Terraform Infrastructure Skeleton

The `terraform/` folder contains a starter infrastructure design for key AWS resources used in the architecture, including:

- S3 data lake buckets
- Kinesis stream
- SQS action queues
- SNS alert topic

This Terraform is intentionally lightweight so the project stays focused on system design and learning instead of full production deployment complexity.

## Screenshots

Recommended screenshots are listed in `docs/screenshot-checklist.md`.

## Future Improvements

- Replace rule-based scoring with a trained ML model.
- Add a schema registry or stricter JSON schema validation.
- Add unit tests for validation, scoring, and routing logic.
- Deploy the Terraform resources into a sandbox AWS account.
- Add a dashboard mockup for fraud analyst reporting.
- Add CI/CD validation for Python formatting and Terraform checks.

## What This Project Demonstrates

This project demonstrates the ability to translate a business problem into a modern data engineering architecture using streaming ingestion, real-time processing, event-driven actions, governed lake storage, compliance controls, and analytics-ready data design.

---

## Screenshots

---

### Project Structure

This project is organized into documentation, sample data, Python proof-of-concept code, Terraform infrastructure files, screenshots, and a business-facing case study.

![Project structure](screenshots/01-repo-structure.png)

### Local Pipeline Run

The local proof of concept validates sample JSON transactions, masks sensitive fields, applies a basic fraud score, and routes each transaction to `ALLOW`, `REVIEW`, or `BLOCK`.

![Terminal run showing successful pipeline execution](screenshots/03-terminal-run.png)

### Scored Transaction Output

The scored output includes masked transaction records with a calculated `fraud_score`.

![Scored transaction output](screenshots/04-scored-output.png)

### Audit and Decision Output

The audit output preserves the decision, destination, reason, and simple lineage metadata for each transaction.

![Audit output with fraud decisions and lineage](screenshots/05-audit-output.png)

### Terraform Validation

The Terraform skeleton was formatted and validated successfully, showing that the infrastructure-as-code files are syntactically valid.

![Terraform validate output](screenshots/06-terraform-validate.png)

### GitHub Repository

The project is published as a GitHub repository with Python code, Terraform files, architecture documentation, and a case study.

![GitHub repository page](screenshots/07-github-repo.png)