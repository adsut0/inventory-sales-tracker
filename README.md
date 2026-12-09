# Inventory and Sale Tracker 
This is a project designed to facilitate Product management for the fictional Ultrabin store system
The program needs to be able to manage products based on an SKU system with a name, category, price, quantity,
low stock threshold, and finally an activity status.

### Change log
10/16/26 - Created repo and began project.
10/26/26 -  finished product data and validation for prototype.
10/27/26 - the working menu loop is completed and prototype is disregarded, begin working on main file.
11/8/26 - String handling, dictionary implementation, and product class is finished.
11/15/26 - Began working on first implementation of test suite.
11/17/26 - Test suite is finished, reworking some parts of the main program to better accommodate it file searching
11/26/26 - Main program is complete, split the program into different modules models.py, inventory.py, reports.py, storage.py, and main.py.
12/6/26 - Big day, completed persistent json data saving and loading. Also implemented inheritance and recursive helper for counting quantities in reports. Also begin final report and powerpoint
12/7/26 - (birthday update) fixed and reformated some readme issues 
12/9/26 - Finally finished reports and PowerPoint. final commit tonight.

### Setup
1. **Clone the repository**
   ```bash
   git clone https://github.com/adsut0/inventory-sales-tracker.git
   ```
2. **Navigate to the (/src) directory and run main with python3**
   ```bash
   python3 main.py 
   ```
3. **To run the testing suite, run testingsuite.py**
   ```bash
   python3 testingsuite.py 
   ```

### SKU Layout 
| SKU      | Name   | Catagory  | Unit Price | Quantity  | Low-stock Threshold  | Active status |
| -------- | ------ | --------- | ---------- | --------- | -------------------- | ------------- | 
| PRDT-001 | Grapes | Groceries | 3.49       | 40        | 10                   | True 		|
| PRDT-002 | Apples | Groceries | 5.99       | 50        | 7                    | True 		|
| PRDT-003 | Milk   | Groceries | 6.99       | 70        | 15                   | True 		|

*** Inventory line format 

~~**`[SKU] Name: [Name] | Cat: [Category] | Price: $[Unit Price] | Qty: [Quantity] [ALERT if Qty <= Threshold]`**

~~**`Example output`**

~~**`[PRDT-002] Name: Apples | [SKU] - [Name] x [Qty Sold] @ $[Unit Price] = $`**

~~**`Sales receipt line format`**

~~**`[SKU] - [Name] x [Qty Sold] @ $[Unit Price] = $[Subtotal]`**

~~**`PRDT-3 - Milk x 3 @ $6.99 = $20.97`**

~~**`======Acceptance verification======`**

~~**`Known sale: 3 Units`**

~~**`Expected remaining quantities: 14-3 = 11 (passes check)`**

~~**`Expected total: 3*3.49 = $10.47 (passes check)`**


### Project Layout

```text
├── inventory
│   ├── imports
│   └── (Class) InventoryManager
│       ├── add_product
│       ├── search_product
│       ├── restock_product
│       ├── record_sale
│       └── update_product
├── main
│   ├── imports (InventoryManager, load_data, save_data, StorageError)
│   └── Ultrabin Store Management Menu
│       └── if, elif, else loop
├── models
│   ├── normalize_sku
│   ├── normalize_text
│   ├── normalize_price
│   ├── normalize_int
│   ├── validation
│   ├── validation_positive_number
│   ├── validation_nonnegative_number
│   └── Class Product
│       ├── (sku format) __init__
│       ├── restock
│       └── update_fields
├── reports
│   ├── imports
│   ├── inventory_report
│   ├── recursive_total_quantity
│   ├── lowstock_report
│   └── sales_report
├── storage
│   ├── imports
│   ├── directory-searching
│   │   └── Class StorageError(Exception)
│   ├── load_json
│   ├── validate_products
│   ├── validate_sales
│   ├── load_data
│   └── save_data
└── testsuite
    └── imports/directory-searching
        ├── Class TestInventory
        │   ├── setUp
        │   ├── test_add_product
        │   ├── test_search_product
        │   ├── test_restock_product
        │   ├── test_sell_all_stock
        │   ├── test_zero_quantity
        │   ├── test_duplicate_sku
        │   └── test_negative_restock
        └── Class TestDataValidation
            ├── setUp
            ├── tearDown
            ├── test_invalid_product_row
            ├── test_invalid_sales_row
            ├── test_blank_product_inputs
            ├── test_negative_initial_quantity
            ├── test_negative_sale_quantity
            ├── test_malformed_products_json
            ├── test_malformed_sales_json
            └── test_malformed_json_preserves_inventory
```

## DEMO MENU
=========Ultrabin Store Management Menu=========

	1. Add product
	2. Product search
	3. Restocking
	4. Recording a sale
	5. Product Update
	6. Product report
	7. Low stock report
	8. Sales report
	9. Exit

## enter number to make your choice, i.e 1-9
1. Is to create a product with the SKU, name, category, price, quantity, low stock thresh hold, and the status of the product
2. Simply enter the SKU of a product to search it in the system
3. restocking system to add more stock to an existing product, 
   just simply enter the sku of the product and the desired amount
4. works just like restocking but in reverse,
   when a sale is made, record it by entering the sku of the product and the amount sold
5. Updates an existing product with sku, name, category, price, quantity, and low stock threshold
6. Prints a report of the full list of items currently in the inventory
7. Prints a report of all the items currently within the low stock threshold limit
8. Prints a list of all past sales
9. does as it says just exits the program nice and cleanly

## Testing suite

Automated testing script located in the src directory that facilitates 3 normal tests, 2 boundary tests, and 3 failure tests
unittest module is used to implement better recursive testing, and it will run continually until the test is passed

### Valid and non valid

| test                                  | input                                          | expected                         | actual / pass or fail|
| ------------------------------------- | ---------------------------------------------- | -------------------------------- | -------------------- |
| 1 add (normal)                        | "PRDT-001", "Grapes", "Groceries", 3.49, 10, 5 | add successfully                 | test 1 pass          |  
| 2 search (normal)                     | self.store.search_products("grapes")           | finds product                    | test 2 pass          |        
| 3 restock (normal)                    | self.store.restock_product("PRDT-001", 5)      | Successful restock               | test 3 pass          |
| 4 sell all (boundry)                  | self.store.record_sale("PRDT-001", 5)          | product reduced to 0             | test 4 pass	   |
| 5 add with empty stock (boundry)      | "PRDT-001", "Grapes", "Groceries", 3.49, 0, 5  | added produces low stock alert   | test 5 pass	   |
| 6 duplicate (failure)                 | "PRDT-001", "Apples", "Groceries", 5.99, 10, 5 | Value error                      | test 6 pass	   |
| 7 oversale  (failure)                 | self.store.record_sale("PRDT-001", 10)         | Value error                      | test 7 pass	   |
| 8 negative restock (failure)          | self.store.restock_product("PRDT-001", -5)     | Value Error stock unchanged      | test 8 pass	   |


### Json 

| test                                  | input                                                                             | expected                  | actual / pass or fail|
| ------------------------------------- | --------------------------------------------------------------------------------- | ------------------------- | -------------------- |
| 9 Invalid product data (Failure)      | '{"PRDT-001": {"name": "Grapes"}}'                                                | StorageError:             | test 9 pass          |
| 10 Invalid sales (Failure)            |    "product_name": "Grapes","quantity_sold": -5,                                  | StorageError:             | test 10 pass         |         
| 11 Blank product (Failure)            | Blank_inputs=[]                                                                   | ValueError:               | test 11 pass         |
| 12 Negative quantity (Failure)        |self.store.add_product("PRDT-001", "Grapes", "Groceries", 3.49, -5, 5)             | ValueError:               | test 12 pass	       |
| 13 add with empty stock (boundry)     |self.store.restock_product("PRDT-001", -5)                                         | ValeError:                | test 13 pass	       |
| 14 Negative sale (failure)            | self.store.record_sale("PRDT-001", -3)                                            | Value error               | test 14 pass	       |
| 15 Malformed products Json  (failure) | self.products_file.write_text('{"PRDT-001": invalid JSON', encoding="utf-8")      | StorageError:             | test 15 pass	       |
| 16 Malformed Sale Json (failure)      | self.sales_file.write_text('[invalid JSON',encoding="utf-8")                      | StorageError:             | test 16 pass	       |
| 17 Malformed Json perseveres inventory| self.products_file.write_text('{"PRDT-002": invalid JSON', encoding="utf-8")      | StorageError:             | test 17 pass	       |

                                                                                

