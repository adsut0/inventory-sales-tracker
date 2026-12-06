cmdtests
| Test 		| input | expected result             		| Actual result |			|pass or fail
=====================================================================================================================
|option 1.      | 1     | displays the program for option 1	|Enter SKU: 				|Pass
=========================================================================================================
|option 2.	| 2	| displays the program for option 2	|Enter SKU of product:			|Pass
=========================================================================================================
|option 3.	| 3	| displays the program for option 3	|Enter SKU to restock:  		|Pass
=========================================================================================================
|option 4.	| 4	| displays the program for option 4	|Enter SKU sold:			|Pass
=========================================================================================================
|option 5. 	| 5	| displays the program for option 5	|Enter SKU of product to update: 	|Pass
=========================================================================================================
|option 6.	| 6	| displays the program for option 6	|--- COMPLETE INVENTORY ---		|Pass
								| PRDT-001 | Grapes | Groceries | $3.49 | Qty: 35 | Value: $122.15
								| PRDT-002 | Apples | Groceries | $5.99 | Qty: 50 | Value: $299.50
								| PRDT-003 | Milk | Groceries | $6.99 | Qty: 70 | Value: $489.30
Total Inventory Value: $910.95
=========================================================================================================
|option 7.	| 7	| displays the program for option 7	|No low-stock items.			|Pass 
=========================================================================================================
|option 8.	| 8	| displays the program for option 8	|--- SALES HISTORY ---			|Pass
								| 2026-12-06 17:02:48 | sale-1796594568 | Grapes x5 | $17.45
								| Total Revenue: $17.45
=========================================================================================================
|option 9.	| 9	| Exits the cli menu for the program 	| Exiting Ultrabin Store Management Menu|Pass

normalisation tests will be run when JSON data can be entered and data can be recorded in a dictionary
