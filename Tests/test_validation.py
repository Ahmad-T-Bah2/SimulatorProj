import unittest
import pandas as pd

from validators.validation import (
    check_trade_id, 
    check_duplicate_rows,
    check_quantity)

class TestTradeValidation(unittest.TestCase):
    
    def test_invalid_trade_id(self):
        trades = pd.DataFrame({"trade_id":["TRD-A1B2C3D4E5", "INVALID123"]
    })
        result = check_trade_id(trades)
        self.assertFalse(result[0].iloc[0])
        self.assertTrue(result[0].iloc[1])

    def test_duplicate_rows(self):
        trades = pd.DataFrame({
        "trade_id": ["TRD-A1B2C3D4E5", "TRD-A1B2C3D4E5"],
        "buyer": ["John", "John"],
        "seller": ["Mike", "Mike"],
        "price": [100, 100]
    })
        result = check_duplicate_rows(trades)
        self.assertFalse(result.iloc[0])
        self.assertTrue(result.iloc[1])

    def test_invalid_quantity(self):
        trades = pd.DataFrame({
        "trade_id": [
            "TRD-A1B2C3D4E5",
            "TRD-B1C2D3E4F5",
            "TRD-C1D2E3F4A5",
            "TRD-D1E2F3A4B5"
        ],
        "quantity": [50, 60000, 150.5, 500]
    })

        result = check_quantity(trades)

        self.assertTrue(result[2].iloc[0])
        self.assertTrue(result[2].iloc[1])
        self.assertTrue(result[1].iloc[2])
        self.assertFalse(result[2].iloc[3])