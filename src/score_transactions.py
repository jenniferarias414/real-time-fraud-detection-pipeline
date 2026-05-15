"""
score_transactions.py

This file contains a simple rule-based fraud scoring function.

In the full AWS architecture, this logic would be replaced or enhanced by:
- Amazon Managed Service for Apache Flink for real-time stream processing
- Amazon DynamoDB as a low-latency feature store
- Amazon SageMaker real-time endpoint for ML-based fraud scoring

For this local proof of concept, we use simple rules so the project is easy to run.
"""


def score_transaction(transaction: dict) -> dict:
    """
    Add a fraud score to a transaction.

    The score is intentionally simple:
    - Higher transaction amount increases risk
    - Cross-border transactions increase risk
    - High-risk merchant categories increase risk
    - New or unknown devices increase risk

    Score range:
    - 0.00 = very low risk
    - 1.00 = very high risk
    """
    score = 0.05

    amount = transaction.get("amount", 0)
    merchant_category = transaction.get("merchant_category", "").lower()
    country = transaction.get("country", "").upper()
    device_trust_level = transaction.get("device_trust_level", "unknown").lower()
    is_cross_border = transaction.get("is_cross_border", False)

    if amount >= 500:
        score += 0.20

    if amount >= 1000:
        score += 0.25

    if merchant_category in ["electronics", "crypto", "gift_cards", "luxury_goods"]:
        score += 0.20

    if is_cross_border:
        score += 0.20

    if device_trust_level in ["new", "unknown"]:
        score += 0.15

    # Keep score between 0 and 1.
    score = min(round(score, 2), 1.0)

    scored_transaction = transaction.copy()
    scored_transaction["fraud_score"] = score

    return scored_transaction
