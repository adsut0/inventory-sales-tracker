#Imports
from inventory import (InventoryManager, Product)
from storage import (load_data, save_data, StorageError)
from operator import itemgetter
#initialize store data
store = InventoryManager()

try:
    products, sales = load_data()
    for sku, data in products.items():
        product = Product(
            sku,
            data["name"],
            data["category"],
            data["unit_price"],
            data["quantity"],
            data["low_stock_threshold"],
            data["active_status"]
        )

        store.inventory[sku] = product

    store.sales = sales

    print("Saved inventory and sales loaded successfully.")

except StorageError as error:
    print(f"Storage warning: {error}")
    print("Starting with an empty inventory and sales history.")

# COMMAND LINE MENU
def main():
    while True:
        print("\n========= Ultrabin Store Management Menu =========")
        print("1. Add product")
        print("2. Product search")
        print("3. Restock product")
        print("4. Record a sale")
        print("5. Product update")
        print("6. Inventory report")
        print("7. Low stock report")
        print("8. Sales report")
        print("9. Exit")
        choice = input("Enter your selection: ")

        try:
            # ADD PRODUCT
            if choice == "1":
                sku = input("Enter SKU: ")
                name = input("Enter product name: ")
                category = input("Enter product category: ")
                price = input("Enter unit price: ")
                qty = input("Enter unit quantity: ")
                threshold = input("Enter low stock threshold: ")

                active_input = input("Confirm whether product is active (True or False): ").strip().lower()
                active_status = active_input == "true"

                store.add_product(sku, name, category, price, qty, threshold, active_status)
                save_data(store.inventory, store.sales)
                print("Product added and saved successfully!")

            # PRODUCT SEARCH
            elif choice == "2":
                query = input("Enter SKU or product name: ")

                results = store.search_products(query)

                if results:
                    print(f"\nFound {len(results)} matching product(s):")

                    for product in results:
                        print(f"\nSKU: {product.sku}")
                        print(f"Name: {product.name}")
                        print(f"Category: {product.category}")
                        print(f"Price: ${product.unit_price:.2f}")
                        print(f"Quantity: {product.quantity}")
                        print(f"Active: {product.active_status}")
                else:
                    print("No products found.")

            # RESTOCK PRODUCT
            elif choice == "3":
                sku = input("Enter SKU to restock: ")
                amount = input("Enter quantity to add: ")
                store.restock_product(sku, amount)
                save_data(store.inventory, store.sales)
                print("Product restocked and saved successfully!")

            # RECORD SALE
            elif choice == "4":
                sku = input("Enter SKU sold: ")
                amount = input("Enter quantity sold: ")
                save_data(store.inventory, store.sales)
                store.record_sale(sku, amount)
                print("Sale Recorded successfully!")

            # UPDATE PRODUCT
            elif choice == "5":
                sku = input("Enter SKU of product to update: ")
                print("Leave any field blank to keep its current value.")

                updates = {}
                name = input("New product name: ").strip()
                category = input("New category: ").strip()
                price = input("New unit price: ").strip()
                qty = input("New quantity: ").strip()
                threshold = input("New low stock threshold: ").strip()

                if name:
                    updates["name"] = name
                if category:
                    updates["category"] = category
                if price:
                    updates["unit_price"] = price
                if qty:
                    updates["quantity"] = qty
                if threshold:
                    updates["low_stock_threshold"] = threshold
                store.update_product(sku, **updates)
                save_data(store.inventory, store.sales)
                print("Product updated successfully!")

            # INVENTORY REPORT
            elif choice == "6":
                print("\n--- COMPLETE INVENTORY ---")
                total_value = 0
                for sku, product in sorted(store.inventory.items()):
                    if product.active_status:
                        value = product.unit_price * product.quantity
                        total_value += value
                        print(
                            f"{sku} | {product.name} | "
                            f"{product.category} | "
                            f"${product.unit_price:.2f} | "
                            f"Qty: {product.quantity} | "
                            f"Value: ${value:.2f}" )
                print(f"Total Inventory Value: ${total_value:.2f}")

            # LOW STOCK REPORT
            elif choice == "7":
                print("\n--- LOW STOCK ALERTS ---")
                found = False
                for sku, product in sorted(store.inventory.items()):
                    if (product.active_status and
                        product.quantity <= product.low_stock_threshold):
                        found = True
                        print(
                            f"{sku} | {product.name} | "
                            f"Stock: {product.quantity} | "
                            f"Threshold: {product.low_stock_threshold}" )


                if not found:
                    print("No low-stock items.")

            # SALES REPORT
            elif choice == "8":
                print("\n--- SALES HISTORY ---")
                if not store.sales:
                    print("No sales recorded yet.")
                else:
                    total_revenue = 0
                    for sale in sorted(store.sales, key=itemgetter("timestamp")):
                        total_revenue += sale["total_amount"]
                        print(
                            f"{sale['timestamp']} | "
                            f"{sale['sale_id']} | "
                            f"{sale['product_name']} x"
                            f"{sale['quantity_sold']} | "
                            f"${sale['total_amount']:.2f}"
                        )
                    print(f"Total Revenue: ${total_revenue:.2f}")

            # EXIT
            elif choice == "9":
                try:
                    save_data(store.inventory, store.sales)
                    print("Data saved successfully.")

                except StorageError as e:
                    print(f"Warning: Could not save data: {e}")

                print("Exiting Ultrabin Store Management Menu.")
                break
            else:
                print("Invalid selection. Please enter a number from 1 to 9.")

        except ValueError as e:
            print(f"Input or validation error: {e}")
        except KeyError as e:
            print(f"Product error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

# Program entry point
if __name__ == "__main__":
    main()
