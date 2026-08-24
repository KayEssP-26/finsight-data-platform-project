"""Normalize validated transaction CSV files for downstream processing."""

from pathlib import Path

import pandas as pd

from src.validation.transactions import validate_transactions, load_transactions


def ingest_csv(input_path: str | Path, output_path: str | Path) -> pd.DataFrame:
    """Validate, normalize, and persist a transaction CSV."""

    frame = load_transactions(input_path)
    validation = validate_transactions(frame)
    if not validation.passed:
        failed_checks = ", ".join(
            name for name, passed in validation.checks.items() if not passed
        )
        raise ValueError(f"Transaction validation failed: {failed_checks}")

    normalized = frame.copy()
    normalized["transaction_id"] = range(1, len(normalized) + 1)
    normalized["transaction_datetime"] = pd.to_datetime(normalized["TX_DATETIME"])
    normalized["transaction_date"] = normalized["transaction_datetime"].dt.date
    normalized["transaction_hour"] = normalized["transaction_datetime"].dt.hour
    normalized["amount"] = pd.to_numeric(normalized["TX_AMOUNT"])
    normalized["is_fraud"] = pd.to_numeric(normalized["TX_FRAUD"]).astype(int)
    normalized["customer_id"] = normalized["CUSTOMER_ID"]
    normalized["merchant_id"] = normalized["TERMINAL_ID"]

    columns = [
        "transaction_id",
        "customer_id",
        "merchant_id",
        "transaction_datetime",
        "transaction_date",
        "transaction_hour",
        "amount",
        "is_fraud",
    ]
    normalized = normalized[columns]
    if not normalized["transaction_id"].is_unique:
        raise ValueError("Generated transaction IDs are not unique")

    destination = Path(output_path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    normalized.to_csv(destination, index=False)
    return normalized
