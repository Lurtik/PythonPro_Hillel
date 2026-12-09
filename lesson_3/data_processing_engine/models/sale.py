import math

VALID_STATUSES = {"completed", "cancelled", "pending"}
REQUIRED_FIELDS = ("id", "product", "category", "quantity", "price", "status")


class Sale:
    total_attempts = 0
    created_count = 0

    def __init__(self, row):
        Sale.total_attempts += 1

        if None in row:
            raise ValueError("Row has more fields than the header")

        for field in REQUIRED_FIELDS:
            value = row.get(field)
            if value is None or str(value).strip() == "":
                raise ValueError(f"Missing: {field} field")

        try:
            sale_id = int(str(row["id"]).strip())
        except ValueError:
            raise ValueError("id should be an integer")
        if sale_id <= 0:
            raise ValueError("id must be bigger than 0")

        try:
            quantity = int(str(row["quantity"]).strip())
        except ValueError:
            raise ValueError("quantity should be an integer")
        if quantity <= 0:
            raise ValueError("quantity must be bigger than 0")

        try:
            price = float(str(row["price"]).strip())
        except ValueError:
            raise ValueError("price must be a number")
        if not math.isfinite(price) or price <= 0:
            raise ValueError("price must be bigger than 0")

        status = str(row["status"]).strip().lower()
        if status not in VALID_STATUSES:
            raise ValueError(f"Unacceptable status: {status}")

        self.id = sale_id
        self.product = str(row["product"]).strip()
        self.category = str(row["category"]).strip()
        self.quantity = quantity
        self.price = price
        self.status = status

        Sale.created_count += 1

    @property
    def revenue(self):
        return self.quantity * self.price