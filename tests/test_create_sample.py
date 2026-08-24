import tempfile
import unittest
from pathlib import Path

import pandas as pd

from src.ingestion.create_sample import create_sample


class CreateSampleTests(unittest.TestCase):
    def test_create_sample_is_reproducible_and_sorted(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            directory = Path(temporary_directory) / "raw"
            directory.mkdir()
            frame = pd.DataFrame(
                {
                    "TX_DATETIME": pd.date_range("2024-01-01", periods=6, freq="h"),
                    "CUSTOMER_ID": range(6),
                    "TERMINAL_ID": [1] * 6,
                    "TX_AMOUNT": [10.0] * 6,
                    "TX_FRAUD": [0] * 6,
                }
            )
            frame.to_pickle(directory / "2024-01-01.pkl")
            first_path = Path(temporary_directory) / "first.csv"
            second_path = Path(temporary_directory) / "second.csv"

            first = create_sample(directory, first_path, rows=4)
            second = create_sample(directory, second_path, rows=4)

            self.assertEqual(first["CUSTOMER_ID"].tolist(), second["CUSTOMER_ID"].tolist())
            self.assertTrue(first["TX_DATETIME"].is_monotonic_increasing)
            self.assertTrue(first_path.exists())


if __name__ == "__main__":
    unittest.main()
