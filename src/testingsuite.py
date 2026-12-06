#TESTING SUITE
import unittest
import sys
import tempfile

from pathlib import Path
from unittest.mock import patch

# Add src directory to Python module search path
SRC_DIR = Path(__file__).resolve().parent

if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

# Import project modules
from inventory import InventoryManager
from storage import load_data, StorageError


class TestInventory(unittest.TestCase):

    def setUp(self):
        self.store = InventoryManager()

# TEST 1: Add a product (Normal)

    def test_add_product(self):
        self.store.add_product("PRDT-001", "Grapes", "Groceries", 3.49, 10, 5)

        self.assertIn("PRDT-001", self.store.inventory)
        self.assertEqual(self.store.inventory["PRDT-001"].name, "Grapes")

# TEST 2: Search for a product (Normal)

    def test_search_product(self):
        self.store.add_product("PRDT-001", "Grapes", "Groceries", 3.49, 10, 5)

        results = self.store.search_products("grapes")

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].name, "Grapes")

# TEST 3: Restock a product (Normal)

    def test_restock_product(self):
        self.store.add_product("PRDT-001", "Grapes", "Groceries", 3.49, 5, 5)
        self.store.restock_product("PRDT-001", 5)

        self.assertEqual(self.store.inventory["PRDT-001"].quantity, 10)

# TEST 4: Sell all available stock (Boundary)

    def test_sell_all_stock(self):
        self.store.add_product("PRDT-001", "Grapes", "Groceries", 3.49, 5, 5)
        self.store.record_sale("PRDT-001", 5)

        self.assertEqual(self.store.inventory["PRDT-001"].quantity, 0)
        self.assertEqual(len(self.store.sales), 1)

# TEST 5: Add product with zero stock (Boundary)

    def test_zero_quantity(self):
        self.store.add_product("PRDT-001", "Grapes", "Groceries", 3.49, 0, 5)

        self.assertEqual(self.store.inventory["PRDT-001"].quantity, 0)

# TEST 6: Add duplicate SKU (Failure)

    def test_duplicate_sku(self):
        self.store.add_product("PRDT-001", "Grapes", "Groceries", 3.49, 10, 5)

        with self.assertRaises(ValueError):
            self.store.add_product("PRDT-001", "Apples", "Groceries", 5.99, 10, 5)

# TEST 7: Sell more stock than available (Failure)

    def test_insufficient_stock(self):
        self.store.add_product("PRDT-001", "Grapes", "Groceries", 3.49, 5, 5)

        with self.assertRaises(ValueError):
            self.store.record_sale("PRDT-001", 10)

        self.assertEqual(self.store.inventory["PRDT-001"].quantity, 5)
        self.assertEqual(len(self.store.sales), 0)

# TEST 8: Restock with negative quantity (Failure)

    def test_negative_restock(self):
        self.store.add_product("PRDT-001", "Grapes", "Groceries", 3.49, 5, 5)

        with self.assertRaises(ValueError):
            self.store.restock_product("PRDT-001", -5)

        self.assertEqual(self.store.inventory["PRDT-001"].quantity, 5)

# Defines a digital inventory so no json data is affected in testing
class TestDataValidation(unittest.TestCase):

    def setUp(self):
        self.store = InventoryManager()

        self.temp_dir = tempfile.TemporaryDirectory()
        self.data_dir = Path(self.temp_dir.name)

        self.products_file = self.data_dir / "products.json"
        self.sales_file = self.data_dir / "sales.json"

        self.patcher = patch.multiple(
            "storage",
            DATA_DIR=self.data_dir,
            PRODUCTS_FILE=self.products_file,
            SALES_FILE=self.sales_file
        )

        self.patcher.start()

    def tearDown(self):
        self.patcher.stop()
        self.temp_dir.cleanup()

# TEST 9: Invalid product data row (Failure)

    def test_invalid_product_row(self):
        self.products_file.write_text('{"PRDT-001": {"name": "Grapes"}}', encoding="utf-8")

        with self.assertRaises(StorageError):
            load_data()

# TEST 10: Invalid sales data row (Failure)

    def test_invalid_sales_row(self):
        self.products_file.write_text('{}', encoding="utf-8")
        self.sales_file.write_text('''
            [
                {
                    "timestamp": "2026-12-06 14:00:00",
                    "sale_id": "sale-001",
                    "product_name": "Grapes",
                    "quantity_sold": -5,
                    "total_amount": 17.45
                }
            ]
            ''',
            encoding="utf-8"
        )

        with self.assertRaises(StorageError):
            load_data()

# TEST 11: Blank product inputs (Failure)

    def test_blank_product_inputs(self):
        blank_inputs = [
            ("", "Grapes", "Groceries"),
            ("PRDT-001", "", "Groceries"),
            ("PRDT-001", "Grapes", "")
        ]

        for sku, name, category in blank_inputs:
            with self.subTest(sku=sku, name=name, category=category):
                with self.assertRaises(ValueError):
                    self.store.add_product(sku, name, category, 3.49, 10, 5)

# TEST 12: Negative starting quantity (Failure)

    def test_negative_initial_quantity(self):
        with self.assertRaises(ValueError):
            self.store.add_product("PRDT-001", "Grapes", "Groceries", 3.49, -5, 5)

# TEST 13: Negative restock quantity (Failure)

    def test_negative_restock_quantity(self):
        self.store.add_product("PRDT-001", "Grapes", "Groceries", 3.49, 10, 5)

        with self.assertRaises(ValueError):
            self.store.restock_product("PRDT-001", -5)

        self.assertEqual(self.store.inventory["PRDT-001"].quantity, 10)

# TEST 14: Negative sale quantity (Failure)

    def test_negative_sale_quantity(self):
        self.store.add_product("PRDT-001", "Grapes", "Groceries", 3.49, 10, 5)

        with self.assertRaises(ValueError):
            self.store.record_sale("PRDT-001", -3)

        self.assertEqual(self.store.inventory["PRDT-001"].quantity, 10)
        self.assertEqual(len(self.store.sales), 0)

# TEST 15: Malformed products JSON (Failure)

    def test_malformed_products_json(self):
        self.products_file.write_text('{"PRDT-001": invalid JSON', encoding="utf-8")
        with self.assertRaises(StorageError):
            load_data()

# TEST 16: Malformed sales JSON (Failure)

    def test_malformed_sales_json(self):
        self.products_file.write_text('{}', encoding="utf-8")
        self.sales_file.write_text('[invalid JSON',encoding="utf-8")

        with self.assertRaises(StorageError):
            load_data()

# TEST 17: Malformed JSON preserves existing inventory (Failure)

    def test_malformed_json_preserves_inventory(self):
        self.store.add_product("PRDT-001", "Grapes", "Groceries", 3.49, 10, 5)
        original_quantity = self.store.inventory["PRDT-001"].quantity

        self.products_file.write_text('{"PRDT-002": invalid JSON', encoding="utf-8")

        with self.assertRaises(StorageError):
            products, sales = load_data()

            self.store = InventoryManager(products)
            self.store.sales = sales

        self.assertIn("PRDT-001", self.store.inventory)
        self.assertEqual(self.store.inventory["PRDT-001"].quantity, original_quantity)
        self.assertNotIn("PRDT-002", self.store.inventory)


if __name__ == "__main__":
    unittest.main()
