import json
import os
import tempfile

from pathlib import Path
# DATA DIRECTORY

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
PRODUCTS_FILE = DATA_DIR / "products.json"
SALES_FILE = DATA_DIR / "sales.json"


class StorageError(Exception):
    pass
# LOAD JSON FILE

def load_json(file_path, default):
    if not file_path.exists():
        return default
    try:
        with file_path.open("r", encoding="utf-8") as file:
            return json.load(file)

    except json.JSONDecodeError as error:
        raise StorageError(f"Malformed JSON: {error}") from error

    except OSError as error:
        raise StorageError(f"Unable to read: {error}") from error


# VALIDATE PRODUCT DATA

def validate_products(data):

    if not isinstance(data, dict):
        raise StorageError("Products JSON must contain an object.")

    required_fields = {
        "name",
        "category",
        "unit_price",
        "quantity",
        "low_stock_threshold",
        "active_status"
    }

    for sku, product in data.items():

        if not isinstance(sku, str) or not sku.strip():
            raise StorageError("Invalid SKU in products JSON.")

        if not isinstance(product, dict):
            raise StorageError(f"Invalid product data for {sku}.")

        if not required_fields.issubset(product):
            raise StorageError(f"Missing product fields for {sku}.")

        if not isinstance(product["name"], str):
            raise StorageError(f"Invalid product name for {sku}.")

        if not isinstance(product["category"], str):
            raise StorageError(f"Invalid category for {sku}.")

        price = product["unit_price"]
        quantity = product["quantity"]
        threshold = product["low_stock_threshold"]

        if isinstance(price, bool) or not isinstance(price, (int, float)) or price <= 0:
            raise StorageError(f"Invalid unit price for {sku}.")

        if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity < 0:
            raise StorageError(f"Invalid quantity for {sku}.")

        if isinstance(threshold, bool) or not isinstance(threshold, int) or threshold < 0:
            raise StorageError(f"Invalid stock threshold for {sku}.")

        if not isinstance(product["active_status"], bool):
            raise StorageError(f"Invalid active status for {sku}.")


# VALIDATE SALES DATA

def validate_sales(data):

    if not isinstance(data, list):
        raise StorageError("Sales JSON must contain a list.")

    required_fields = {
        "timestamp",
        "sale_id",
        "product_name",
        "quantity_sold",
        "total_amount"
    }

    for sale in data:

        if not isinstance(sale, dict):
            raise StorageError("Invalid sales record.")

        if not required_fields.issubset(sale):
            raise StorageError("Missing fields in sales record.")

        if not all(isinstance(sale[field], str) and sale[field].strip()
            for field in ("timestamp", "sale_id", "product_name")):
            raise StorageError("Invalid sales record text fields.")

        quantity = sale["quantity_sold"]
        amount = sale["total_amount"]

        if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity <= 0:
            raise StorageError("Invalid quantity in sales record.")

        if isinstance(amount, bool) or not isinstance(amount, (int, float)) or amount < 0:
            raise StorageError("Invalid total amount in sales record.")


# LOAD PRODUCTS AND SALES

def load_data():
    products = load_json(PRODUCTS_FILE, {})
    sales = load_json(SALES_FILE, [])

    validate_products(products)
    validate_sales(sales)

    return products, sales


# SAVE JSON
def save_json(file_path, data):
    temp_path = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8",dir=DATA_DIR,delete=False) as temp_file:
            json.dump(data, temp_file, indent=4, ensure_ascii=False)
            temp_file.write("\n")
            temp_file.flush()
            os.fsync(temp_file.fileno())

            temp_path = Path(temp_file.name)

        os.replace(temp_path, file_path)

    except (OSError, TypeError, ValueError) as error:

        if temp_path and temp_path.exists():
            temp_path.unlink()

        raise StorageError(f"Unable to save {file_path.name}: {error}") from error


# SAVE PRODUCTS AND SALES
def save_data(inventory, sales):
    products_data = {}
    for sku, product in inventory.items():
        products_data[sku] = {
            "name": product.name,
            "category": product.category,
            "unit_price": product.unit_price,
            "quantity": product.quantity,
            "low_stock_threshold": product.low_stock_threshold,
            "active_status": product.active_status
        }

    validate_products(products_data)
    validate_sales(sales)

    save_json(PRODUCTS_FILE, products_data)
    save_json(SALES_FILE, sales)
