class Product:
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
        if not value:
            raise ValueError("Назва не може бути порожньою")
        self._name = value

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("Ціна не може бути від'ємною")
        self._price = value

    @property
    def quantity(self):
        return self._quantity

    @quantity.setter
    def quantity(self, value):
        if value < 0:
            raise ValueError("Кількість не може бути від'ємною")
        self._quantity = value

    @property
    def category(self):
        return self._category

    @category.setter
    def category(self, value):
        if not value:
            raise ValueError("Категорія не може бути порожньою")
        self._category = value

    def increase_stock(self, amount):
        self.quantity += amount

    def decrease_stock(self, amount):
        self.quantity -= amount  

    def calculate_total_value(self):
        return self.price * self.quantity

    def __eq__(self, other):
        return (self.name, self.price, self.category) == (other.name, other.price, other.category)

    def __lt__(self, other):
        return self.price < other.price

    def __add__(self, other):
        self.quantity += other.quantity
        return self

    def __mul__(self, number):
        self.quantity *= number
        return self