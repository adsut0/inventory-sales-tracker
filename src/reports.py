# INVENTORY, LOW STOCK, AND SALES REPORT
from operator import itemgetter

def inventory_report(inventory):
    print("\n--- COMPLETE INVENTORY ---")
    total_value = 0
    for sku, item in sorted(inventory.items()):
        if item["active_status"]:
            value = item["unit_price"] * item["quantity"]
            total_value += value
            print(f"{sku} | {item['name']} ({item['category']}) | ${item['unit_price']:.2f} | Qty: {item['quantity']} | Value: ${value:.2f}")
    print(f"Total Inventory Value: ${total_value:.2f}")

def recursive_total_quantity(sales, index=0):
# BASE CASE
    if index >= len(sales):
        return 0
# RECURSIVE CASE
    return sales[index]["quantity_sold"] + recursive_total_quantity(sales, index + 1)
def low_stock_report(inventory):
    print("\n--- LOW STOCK ALERTS ---")
    found = False
    for sku, item in sorted(inventory.items()):
        if item["active_status"] and item["quantity"] <= item["low_stock_threshold"]:
            found = True
            print(f"{sku} | {item['name']} | Stock: {item['quantity']} (Threshold: {item['low_stock_threshold']})")
    if not found:
        print("No low-stock items.")

def sales_report(sales):
  print("\n--- SALES HISTORY ---")
  if not sales:
    print("No sales recorded yet.")
    return

  total_revenue = 0
  for sale in sorted(sales, key=itemgetter("timestamp")):
    total_revenue += sale["total_amount"]
    print(f"{sale['timestamp']} | {sale['sale_id']} | {sale['product_name']}")
    print(f" x{sale['quantity_sold']} | ${sale['total_amount']:.2f}")

  print(f"Total Revenue: ${total_revenue:.2f}")