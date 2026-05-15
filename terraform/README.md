# Terraform Skeleton

This folder contains a lightweight Terraform skeleton for the AWS resources that represent the core project architecture.

## Resources Included

- S3 raw zone bucket
- S3 scored zone bucket
- S3 audit zone bucket
- Kinesis transaction stream
- SQS block queue
- SQS review queue
- SNS fraud alerts topic

## Initialize Terraform

```bash
cd terraform
terraform init
terraform fmt
terraform validate
```

## Optional Plan

Only run this if you are using an AWS sandbox account and understand that cloud resources may create costs.

```bash
terraform plan
```

## Cleanup

If you deploy resources, clean them up when finished:

```bash
terraform destroy
```
