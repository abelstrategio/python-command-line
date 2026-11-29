import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

"""
Using unittest to test the validation.py module.
They call the run_validation function with different paths and mocked CSV data
so they can test the validation without needing actual files on disk.
"""

import pandas as pd

from validation import run_validation

"""
Helper function to create a trade row with valid sample values.
"""
def trade(**changes):
    row = {
        "trade_id": "TRD-0123456789",
        "instrument_id": "MRCX",
        "instrument_type": "Equity",
        "trade_date": "2025-03-02",
        "buyer": "Buyer Inc",
        "seller": "Seller Inc",
        "quantity": "100",
        "price": "25.50",
        "trade_status": "SETTLED",
    }
    row.update(changes)
    return row


"""
Unit tests for the run_validation function in validation.py.
It uses temp dicts and fake CSV data to run the tests.
"""
class RunValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)

        self.folder = Path(self.temp_dir.name)
        self.trade_path = self.folder / "input.csv"
        self.report_path = self.folder / "report.json"
        self.clean_path = self.folder / "meridian_trades_cleaned.csv"


    """
    Helper method to run the validation with mocked CSV data.
    """
    def run_with_rows(self, rows):
        with (
            patch("validation.readCSV", return_value=rows),
            patch("validation.referenceLoad", return_value=[]),
            patch("validation.write_report"),
        ):
            issues = run_validation(
                self.trade_path,
                self.folder / "reference.csv",
                self.report_path,
            )

        cleaned = pd.read_csv(self.clean_path)
        return issues, cleaned

    """
    Missing instrument_id is reported and excluded from the cleaned output.
    """
    def test_missing_instrument_id_is_reported_and_excluded(self):
        issues, cleaned = self.run_with_rows([trade(instrument_id="")])

        self.assertEqual(len(issues["missing_instrument_ids"]), 1)
        self.assertTrue(cleaned.empty)


    """
    Negative price is reported and excluded from the cleaned output.
    """
    def test_negative_price_is_reported_and_excluded(self):
        issues, cleaned = self.run_with_rows([
            trade(),
            trade(trade_id="TRD-9876543210", price="-10"),
        ])

        self.assertEqual(len(issues["invalid_prices"]), 1)
        self.assertEqual(cleaned["trade_id"].tolist(), ["TRD-0123456789"])


    """
    Exact duplicate is reported and only one copy is kept.
    """
    def test_exact_duplicate_is_reported_and_only_one_copy_kept(self):
        first = trade()
        exact_copy = trade()
        another = trade(trade_id="TRD-9876543210")

        issues, cleaned = self.run_with_rows([first, exact_copy, another])

        self.assertEqual(len(issues["duplicate_rows"]), 2)
        self.assertEqual(len(cleaned), 2)
        self.assertEqual(cleaned["trade_id"].tolist(), [
            "TRD-0123456789",
            "TRD-9876543210",
        ])


if __name__ == "__main__":
    unittest.main()