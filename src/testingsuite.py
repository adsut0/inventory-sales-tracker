import unittest
import importlib.util
import os

file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),"main.py")
spec = importlib.util.spec_from_file_location("main", file_path)
main = importlib.util.module_from_spec(spec)
spec.loader.exec_module(main)

InventoryManager = main.InventoryManager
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

if __name__ == "__main__":
    unittest.main()