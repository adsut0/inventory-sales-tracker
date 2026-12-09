# Normalizations
def normalize_sku(sku):
    if not isinstance(sku,str):
        raise ValueError("Validation Error: SKU must start with text")
    return sku.strip().upper()

def normalize_text(text):
    if not isinstance(text, str):
        raise ValueError("ValidationError: Input must be text")
    return " ".join(text.strip().split()).title()

def normalize_price(price):
    try:
        return round(float(price), 2)
    except (ValueError, TypeError):
        raise ValueError("Validation Error: Price must be a valid number")

def normalize_int(val, field_name="Value"):
    try:
        return int(val)
    except (ValueError, TypeError):
        raise ValueError("Validation Error: Price must be a valid number")

# Validations
def validation(val, field_name):
    if not isinstance(val, str) or not val.strip():
        raise ValueError(f"Validation Error: {field_name} cannot be empty.")
    return val.strip()

def validation_positive_number(val, field_name):
    if isinstance(val, bool) or not isinstance(val, (int, float)) or val <= 0:
        raise ValueError(f"Validation Error: {field_name} must be a positive number.")
    return val

def validation_nonnegative_number(val, field_name=None):
    if isinstance(val, bool) or not isinstance(val, (int, float)) or val < 0:
        raise ValueError(f"Validation Error: {field_name or 'Value'} must be 0 or greater.")
    return val

# Defining the SKU format
class Product:
    def __init__(self, sku, name, category, unit_price, quantity, low_stock_threshold, active_status=True):
        self.sku = validation(normalize_sku(sku), "SKU")
        self.name = validation(normalize_text(name), "Product Name")
        self.category = validation(normalize_text(category), "Category")
        self.unit_price = validation_positive_number(normalize_price(unit_price), "Unit Price")
        self.quantity = int(validation_nonnegative_number(normalize_int(quantity, "Quantity"), "Quantity"))
        self.low_stock_threshold = int(validation_nonnegative_number(normalize_int(low_stock_threshold, "Low Stock Threshold"),"Low Stock Threshold"))
        self.active_status = bool(active_status)

    def restock(self, amount):
        clean_amount = validation_positive_number(normalize_int(amount, "Restock Quantity"), "Restock Quantity")
        self.quantity += clean_amount

    def update_fields(self, **updates):
        field_rules = {
            "name": (normalize_text, validation, "Product Name"),
            "category": (normalize_text, validation, "Category"),
            "unit_price": (normalize_price, validation_positive_number, "Unit Price"),
            "quantity": (normalize_int, validation_nonnegative_number, "Quantity"),
            "low_stock_threshold": (normalize_int, validation_nonnegative_number, "Low Stock Threshold"),
        }

        for field, value in updates.items():
            if field in field_rules:
                normalizer, validator, label = field_rules[field]
                if field in ["quantity", "low_stock_threshold", "unit_price"]:
                    normalized = normalizer(value, label)
                else:
                    normalized = normalizer(value)
                cleaned_value = validator(normalized, label)
                if field in ["quantity", "low_stock_threshold"]:
                    cleaned_value = int(cleaned_value)
                setattr(self, field, cleaned_value)

            elif field == "active_status":
                self.active_status = bool(updates["active_status"])

