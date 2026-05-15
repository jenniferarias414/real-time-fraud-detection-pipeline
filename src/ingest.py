"""
ingest.py

This script simulates the ingestion portion of a real-time fraud detection pipeline.

In the full AWS architecture:
- API Gateway receives transaction events from apps, merchants, POS systems, and partner APIs.
- Kinesis Data Streams buffers the streaming events.
- Lambda validates/masks/enriches events before sending them downstream.

In this local proof of concept:
- We read sample JSON transaction events from data/sample/transactions.jsonl.
- We validate each event.
- We write raw, scored, and audit outputs into local output folders.
"""

import json
from pathlib import Path

from validate import is_valid_transaction, mask_sensitive_fields
from score_transactions import score_transaction
from route_decisions import route_decision


INPUT_FILE = Path("data/sample/transactions.jsonl")
OUTPUT_RAW = Path("output/raw/raw_transactions.jsonl")
OUTPUT_SCORED = Path("output/scored/scored_transactions.jsonl")
OUTPUT_AUDIT = Path("output/audit/fraud_decisions.jsonl")


def ensure_output_folders() -> None:
    """Create output folders if they do not already exist."""
    OUTPUT_RAW.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_SCORED.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_AUDIT.parent.mkdir(parents=True, exist_ok=True)


def append_jsonl(file_path: Path, record: dict) -> None:
    """
    Append one dictionary as a JSON line.

    JSONL means JSON Lines:
    - each line is one JSON object
    - common format for streaming-style event data
    """
    with file_path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")


def main() -> None:
    ensure_output_folders()

    # Clear old output files each time we run the demo.
    for output_file in [OUTPUT_RAW, OUTPUT_SCORED, OUTPUT_AUDIT]:
        if output_file.exists():
            output_file.unlink()

    processed_count = 0
    invalid_count = 0

    with INPUT_FILE.open("r", encoding="utf-8") as source:
        for line in source:
            transaction = json.loads(line)

            # Step 1: Validate required fields.
            # In AWS, this would happen in Lambda before data enters the scoring pipeline.
            if not is_valid_transaction(transaction):
                invalid_count += 1
                continue

            # Step 2: Mask sensitive fields before writing to analytics/audit outputs.
            # This represents compliance controls for PCI DSS, AML, GDPR-style requirements.
            masked_transaction = mask_sensitive_fields(transaction)

            # Step 3: Store the original validated event in the raw zone.
            append_jsonl(OUTPUT_RAW, masked_transaction)

            # Step 4: Calculate a simple fraud score.
            # In a production system, this would call SageMaker or another ML endpoint.
            scored_transaction = score_transaction(masked_transaction)

            # Step 5: Route the scored transaction to ALLOW, REVIEW, or BLOCK.
            # In AWS, EventBridge/SQS/SNS would help route and trigger downstream actions.
            decision_record = route_decision(scored_transaction)

            append_jsonl(OUTPUT_SCORED, scored_transaction)
            append_jsonl(OUTPUT_AUDIT, decision_record)

            processed_count += 1

    print(f"Processed {processed_count} valid transactions")
    print(f"Skipped {invalid_count} invalid transactions")
    print(f"Raw output: {OUTPUT_RAW}")
    print(f"Scored output: {OUTPUT_SCORED}")
    print(f"Audit output: {OUTPUT_AUDIT}")


if __name__ == "__main__":
    main()
