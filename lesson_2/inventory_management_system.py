class Product:
    ALLOWED_CATEGORIES = {"Electronics", "Clothing", "Food", "Books", "Toys"}

    def __init__(self, name, price, quantity, category):
        self.name = name
        self.price = price
        self.quantity = quantity
        self.category = category

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Назва не може бути порожньою")
        self._name = value.strip()

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise TypeError("Ціна має бути числом")
        if value < 0:
            raise ValueError("Ціна не може бути від'ємною")
        self._price = value

    @property
    def quantity(self):
        return self._quantity

    @quantity.setter
    def quantity(self, value):
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError("Кількість має бути цілим числом")
        if value < 0:
            raise ValueError("Кількість не може бути від'ємною")
        self._quantity = value

    @property
    def category(self):
        return self._category

    @category.setter
    def category(self, value):
        if value not in self.ALLOWED_CATEGORIES:
            allowed = ", ".join(sorted(self.ALLOWED_CATEGORIES))
            raise ValueError(f"Недопустима категорія '{value}'. Дозволені: {allowed}")
        self._category = value

    @staticmethod
    def _validate_amount(amount):
        if not isinstance(amount, int) or isinstance(amount, bool):
            raise TypeError("Кількість має бути цілим числом")
        if amount <= 0:
            raise ValueError("Кількість має бути більшою за нуль")

    def increase_stock(self, amount):
        self._validate_amount(amount)
        self.quantity += amount

    def decrease_stock(self, amount):
        self._validate_amount(amount)
        if amount > self.quantity:
            raise ValueError("Недостатньо товару на складі")
        self.quantity -= amount

    def calculate_total_value(self):
        return self.price * self.quantity

    def __str__(self):
        return (f"{self.name} | Категорія: {self.category} | "
                f"Ціна: {self.price} | Кількість: {self.quantity}")

    def __eq__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return (self.name, self.category) == (other.name, other.category)

    def __lt__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.price < other.price

    def __add__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        self.quantity += other.quantity
        return self

    def __mul__(self, number):
        if not isinstance(number, int) or isinstance(number, bool):
            return NotImplemented
        if number < 0:
            raise ValueError("Множник не може бути від'ємним")
        self.quantity *= number
        return self