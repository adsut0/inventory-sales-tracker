from datetime import datetime
from models import ( Product, normalize_sku, validation, normalize_int, validation_positive_number)

class InventoryManager:
    def __init__(self, initial_data=None):
        self.inventory = {}
        self.sales = []

        if initial_data:
            self.load_legacy_data(initial_data)

    def load_legacy_data(self, data):
        for sku, item in data.items():
            self.inventory[sku] = Product(
                sku=sku,
                name=item["name"],
                category=item["category"],
                unit_price=item["unit_price"],
                quantity=item["quantity"],
                low_stock_threshold=item["low_stock_threshold"],
                active_status=item["active_status"])
#product management functions

# ADD PRODUCT
    def add_product(self, sku, name, category, unit_price, quantity, low_stock_threshold, active_status=True):
        temp_sku = validation(normalize_sku(sku), "SKU")
        if temp_sku in self.inventory:
            raise ValueError(f"Product '{temp_sku}' already exists.")
        new_product = Product(sku, name, category, unit_price, quantity, low_stock_threshold, active_status)
        self.inventory[new_product.sku] = new_product

# SEARCH PRODUCT
    def search_products(self, query):
        clean_query = query.strip().upper()
        results = [p for sku, p in self.inventory.items() if clean_query in sku or clean_query in p.name.upper()]
        return results

# RESTOCK PRODUCT
    def restock_product(self, sku, amount):
        clean_sku = validation(normalize_sku(sku), "SKU")
        if clean_sku not in self.inventory:
            raise ValueError(f"Product '{clean_sku}' not found in inventory.")
        self.inventory[clean_sku].restock(amount)

# RECORD SALES
    def record_sale(self, sku, quantity_sold):
        clean_sku = validation(normalize_sku(sku), "SKU")
        qty = int(validation_positive_number(normalize_int(quantity_sold, "Quantity Sold"), "Quantity Sold"))

        if clean_sku not in self.inventory:
            raise ValueError(f"Product '{clean_sku}' not found.")

        product = self.inventory[clean_sku]
        if not product.active_status:
            raise ValueError("Cannot sell an inactive product.")
        if product.quantity < qty:
            raise ValueError(f"Insufficient stock. Only {product.quantity} available.")

        product.quantity -= qty
        total_amount = round(product.unit_price * qty, 2)

        self.sales.append({
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "sale_id": f"sale-{int(datetime.now().timestamp())}",
            "product_name": product.name,
            "quantity_sold": qty,
            "total_amount": total_amount})

        print(f"Sale successful! Total: ${total_amount:.2f}")

# UPDATE PRODUCT
    def update_product(self, sku, **updates):
        clean_sku = validation(normalize_sku(sku), "SKU")
        if clean_sku not in self.inventory:
            raise KeyError(f"Product '{clean_sku}' not found.")
        self.inventory[clean_sku].update_fields(**updates)
