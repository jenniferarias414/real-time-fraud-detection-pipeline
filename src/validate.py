"""
validate.py

This file contains helper functions for validating and masking transaction events.

In the full AWS architecture, this logic would likely run in AWS Lambda before events
move deeper into the streaming fraud detection pipeline.
"""

from copy import deepcopy


REQUIRED_FIELDS = [
    "transaction_id",
    "event_time",
    "customer_id",
    "payment_channel",
    "amount",
    "currency",
    "merchant_category",
    "country",
    "device_id",
    "ip_address",
    "card_last4",
    "email",
    "phone",
]


def is_valid_transaction(transaction: dict) -> bool:
    """
    Check whether a transaction has the minimum required fields.

    This is a simplified version of schema validation.
    In a production pipeline, this might use JSON Schema, AWS Glue Schema Registry,
    or another schema validation approach.
    """
    for field in REQUIRED_FIELDS:
        if field not in transaction:
            return False

    if not isinstance(transaction["amount"], (int, float)):
        return False

    if transaction["amount"] <= 0:
        return False

    return True


def mask_sensitive_fields(transaction: dict) -> dict:
    """
    Mask sensitive customer fields before storing or analyzing the event.

    This supports compliance goals such as:
    - protecting cardholder data
    - minimizing exposure of personal information
    - making analytics safer for broader internal access
    """
    masked = deepcopy(transaction)

    if "email" in masked:
        masked["email"] = "***masked-email***"

    if "phone" in masked:
        masked["phone"] = "***masked-phone***"

    if "card_last4" in masked:
        masked["card_last4"] = f"****{masked['card_last4']}"

    return masked
