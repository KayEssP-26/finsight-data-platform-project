import unittest
import tempfile
from pathlib import Path

import pandas as pd

from src.validation.transactions import load_transactions, validate_transactions


class TransactionValidationTests(unittest.TestCase):
    def test_load_transactions_reads_pickle_directory(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            directory = Path(temporary_directory)
            source = pd.DataFrame(
                {
                    "TX_DATETIME": ["2024-01-01 09:00:00"],
                    "CUSTOMER_ID": [1],
                    "TERMINAL_ID": [10],
                    "TX_AMOUNT": [25.50],
                    "TX_FRAUD": [0],
                }
            )
            source.to_pickle(directory / "2024-01-01.pkl")

            result = load_transactions(directory)

            self.assertEqual(len(result), 1)
            self.assertEqual(result.iloc[0]["TX_AMOUNT"], 25.50)

    def test_load_transactions_reads_pickle_file(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            path = Path(temporary_directory) / "transactions.pkl"
            pd.DataFrame(
                {
                    "TX_DATETIME": ["2024-01-01 09:00:00"],
                    "CUSTOMER_ID": [1],
                    "TERMINAL_ID": [10],
                    "TX_AMOUNT": [25.50],
                    "TX_FRAUD": [0],
                }
            ).to_pickle(path)

            result = load_transactions(path)

            self.assertEqual(len(result), 1)

    def test_valid_transactions_pass(self) -> None:
        frame = pd.DataFrame(
            {
                "TX_DATETIME": ["2024-01-01 09:00:00"],
                "CUSTOMER_ID": [1],
                "TERMINAL_ID": [10],
                "TX_AMOUNT": [25.50],
                "TX_FRAUD": [0],
            }
        )

        result = validate_transactions(frame)

        self.assertTrue(result.passed)
        self.assertEqual(result.rows_checked, 1)

    def test_invalid_amount_and_fraud_label_fail(self) -> None:
        frame = pd.DataFrame(
            {
                "TX_DATETIME": ["2024-01-01 09:00:00"],
                "CUSTOMER_ID": [1],
                "TERMINAL_ID": [10],
                "TX_AMOUNT": [-1],
                "TX_FRAUD": [2],
            }
        )

        result = validate_transactions(frame)

        self.assertFalse(result.passed)
        self.assertFalse(result.checks["amount_positive"])
        self.assertFalse(result.checks["fraud_label_valid"])


if __name__ == "__main__":
    unittest.main()
