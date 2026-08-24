"""Run the local FinSight transaction ingestion pipeline."""

import argparse
from pathlib import Path

from src.ingestion.transactions import ingest_csv
from src.validation.transactions import validate_csv


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input",
        type=Path,
        default=Path("data/sample/transactions_sample.csv"),
        help="Path to a source CSV or directory of daily .pkl files.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("data/processed/transactions.csv"),
        help="Path for the normalized transaction CSV.",
    )
    args = parser.parse_args()

    validation = validate_csv(args.input)
    print(f"Rows checked: {validation.rows_checked}")
    for check_name, passed in validation.checks.items():
        print(f"{check_name}: {'PASS' if passed else 'FAIL'}")
    if not validation.passed:
        raise SystemExit("Overall status: FAIL")

    result = ingest_csv(args.input, args.output)
    print(f"Overall status: PASS")
    print(f"Rows written: {len(result)}")
    print(f"Output: {args.output}")


if __name__ == "__main__":
    main()
