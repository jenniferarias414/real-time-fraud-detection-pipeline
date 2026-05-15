"""
route_decisions.py

This file decides what action should happen after a transaction receives a fraud score.

In the full AWS architecture:
- Amazon EventBridge routes the fraud decision event.
- Amazon SQS holds block/review messages safely until downstream services process them.
- Amazon SNS notifies fraud analysts.
- A blocking service can stop suspicious transactions before settlement.
"""


def route_decision(scored_transaction: dict) -> dict:
    """
    Route a scored transaction into one of three outcomes:

    - ALLOW: low risk, continue processing
    - REVIEW: medium risk, notify analysts
    - BLOCK: high risk, block before settlement
    """
    fraud_score = scored_transaction.get("fraud_score", 0)

    if fraud_score >= 0.75:
        decision = "BLOCK"
        destination = "sqs_block_queue"
        reason = "High fraud score requires pre-settlement block."
    elif fraud_score >= 0.40:
        decision = "REVIEW"
        destination = "sqs_review_queue"
        reason = "Medium fraud score requires analyst review."
    else:
        decision = "ALLOW"
        destination = "allow_path"
        reason = "Low fraud score; transaction may continue."

    return {
        "transaction_id": scored_transaction.get("transaction_id"),
        "customer_id": scored_transaction.get("customer_id"),
        "event_time": scored_transaction.get("event_time"),
        "fraud_score": fraud_score,
        "decision": decision,
        "destination": destination,
        "reason": reason,
        "lineage": {
            "source_event_id": scored_transaction.get("transaction_id"),
            "validated_by": "local_lambda_simulation",
            "scored_by": "local_sagemaker_simulation",
            "routed_by": "local_eventbridge_simulation",
        },
    }
