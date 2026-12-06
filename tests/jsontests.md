
| test                                  | input                                                                             | expected                  | actual / pass or fail|
=============================================================================================================================
| 9 Invalid product data (Failure)      | '{"PRDT-001": {"name": "Grapes"}}'                                                | StorageError              | test 9 pass         
=============================================================================================================================
| 10 Invalid sales (Failure)            |    "product_name": "Grapes","quantity_sold": -5,                                  | StorageError              | test 10 pass                  
=============================================================================================================================
| 11 Blank product (Failure)            | Blank_inputs=[]                                                                   | ValueError                | test 11 pass         
=============================================================================================================================
| 12 Negative quantity (Failure)        |self.store.add_product("PRDT-001", "Grapes", "Groceries", 3.49, -5, 5)             | ValueError                | test 12 pass
=============================================================================================================================
| 13 add with empty stock (boundry)     |self.store.restock_product("PRDT-001", -5)                                         | ValeError:                | test 13 pass
=============================================================================================================================
| 14 Negative sale (failure)            | self.store.record_sale("PRDT-001", -3)                                            | Value error               | test 14 pass
=============================================================================================================================
| 15 Malformed products Json  (failure) | self.products_file.write_text('{"PRDT-001": invalid JSON', encoding="utf-8")      | StorageError:             | test 15 pass
============================================================================================================================= 
| 16 Malformed Sale Json (failure)      | self.sales_file.write_text('[invalid JSON',encoding="utf-8")                      | StorageError:             | test 16 pass
============================================================================================================================= 
| 17 Malformed Json perseveres inventory| self.products_file.write_text('{"PRDT-002": invalid JSON', encoding="utf-8")      |StorageError:              | test 17 pass
============================================================================================================================= 
