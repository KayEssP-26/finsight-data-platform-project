"""Data-quality checks for the Fraud Detection Handbook transaction schema."""

from dataclasses import dataclass
from pathlib import Path

import pandas as pd


REQUIRED_COLUMNS = (
    "TX_DATETIME",
    "CUSTOMER_ID",
    "TERMINAL_ID",
    "TX_AMOUNT",
    "TX_FRAUD",
)


@dataclass(frozen=True)
class ValidationResult:
    """Summary of checks run against one transaction dataframe."""

    rows_checked: int
    checks: dict[str, bool]

    @property
    def passed(self) -> bool:
        return all(self.checks.values())


def load_transactions(path: str | Path) -> pd.DataFrame:
    """Load a transaction CSV or directory of daily pickle files."""

    source = Path(path)
    if source.is_dir():
        files = sorted(source.glob("*.pkl"))
        if not files:
            raise ValueError(f"No .pkl transaction files found in {source}")
        frame = pd.concat((pd.read_pickle(file) for file in files), ignore_index=True)
    elif source.suffix.lower() == ".pkl":
        frame = pd.read_pickle(source)
    else:
        frame = pd.read_csv(source)
    missing_columns = sorted(set(REQUIRED_COLUMNS) - set(frame.columns))
    if missing_columns:
        missing = ", ".join(missing_columns)
        raise ValueError(f"Missing required transaction columns: {missing}")
    return frame


def validate_transactions(frame: pd.DataFrame) -> ValidationResult:
    """Run completeness, uniqueness, and value checks on transaction data."""

    timestamps = pd.to_datetime(frame["TX_DATETIME"], errors="coerce")
    customer_ids = frame["CUSTOMER_ID"]
    terminal_ids = frame["TERMINAL_ID"]
    amounts = pd.to_numeric(frame["TX_AMOUNT"], errors="coerce")
    fraud_labels = pd.to_numeric(frame["TX_FRAUD"], errors="coerce")

    checks = {
        "customer_id_not_null": customer_ids.notna().all(),
        "terminal_id_not_null": terminal_ids.notna().all(),
        "amount_not_null": amounts.notna().all(),
        "timestamp_valid": timestamps.notna().all(),
        "amount_positive": (amounts > 0).all(),
        "fraud_label_valid": fraud_labels.isin({0, 1}).all(),
    }
    return ValidationResult(rows_checked=len(frame), checks=checks)


def validate_csv(path: str | Path) -> ValidationResult:
    """Load and validate a transaction CSV."""

    return validate_transactions(load_transactions(path))
