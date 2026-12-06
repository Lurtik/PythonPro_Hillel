from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def get_amount(self):
        pass

    @abstractmethod
    def get_description(self):
        pass

    @abstractmethod
    def process(self):
        pass

class BasicPayment(Payment):

    def __init__(self, amount):
        if isinstance(amount, bool) or not isinstance(amount, (int, float)):
            raise TypeError("Сума має бути числом")
        if amount <= 0:
            raise ValueError("Сума має бути додатною")
        self._amount = float(amount)

    def get_amount(self):
        return self._amount

    def get_description(self):
        return f"Базовий платіж {self._amount:.2f} грн"

    def process(self):
        return f"Платіж оброблено: {self.get_amount():.2f} грн"


