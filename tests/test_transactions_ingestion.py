import tempfile
import unittest
from pathlib import Path

from src.ingestion.transactions import ingest_csv


SAMPLE_PATH = Path(__file__).parents[1] / "data" / "sample" / "transactions_sample.csv"


class TransactionIngestionTests(unittest.TestCase):
    def test_ingestion_creates_analytical_columns_and_output(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            output_path = Path(temporary_directory) / "transactions.csv"

            result = ingest_csv(SAMPLE_PATH, output_path)

            self.assertEqual(len(result), 20_000)
            self.assertEqual(result["transaction_id"].tolist(), list(range(1, 20_001)))
            self.assertEqual(result["transaction_hour"].iloc[0], 0)
            self.assertTrue(output_path.exists())


if __name__ == "__main__":
    unittest.main()
