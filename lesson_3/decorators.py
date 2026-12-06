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
        return "Платіж оброблено"

class PaymentDecorator(Payment):
    def __init__(self, payment):
        if not isinstance(payment, Payment ):
            raise TypeError("Декоратор приймає лише об'єкт Payment")
        self._payment = payment

    def get_amount(self):
        return self._payment.get_amount()

    def get_description(self):
        return self._payment.get_description()

    def process(self):
        return self._payment.process()

class CommissionDecorator(PaymentDecorator):
    def __init__(self, payment):
        super().__init__(payment)
        self._rate = 0.02

    def get_amount(self):
        return self._payment.get_amount() * (1+self._rate)

    def get_description(self):
        return f"{self._payment.get_description()} + комiciя {self._rate * 100:g}%"

class TaxDecorator(PaymentDecorator):
    def __init__(self, payment):
        super().__init__(payment)
        self._rate = 0.05

    def get_amount(self):
        return self._payment.get_amount() * (1+self._rate)

    def get_description(self):
        return f"{self._payment.get_description()} + податок {self._rate * 100:g}%"

class InsuranceDecorator(PaymentDecorator):
    def __init__(self, payment):
        super().__init__(payment)
        self._fee = 50

    def get_amount(self):
        return self._payment.get_amount() + self._fee

    def get_description(self):
        return f"{self._payment.get_description()} + страхування {self._fee:g} грн"

class LoggingDecorator(PaymentDecorator):
    def process(self):
        print(f"[LOG] Початок обробки: {self.get_description()}")
        print(f"[LOG] Сума: {self.get_amount():.2f} грн")
        result = self._payment.process()
        print(f"[LOG] Завершено: {result}, до сплати {self.get_amount():.2f} грн")
        return result

class NotificationDecorator(PaymentDecorator):
    def __init__(self, payment, recipient = "client@example.com"):
        super().__init__(payment)
        self._recipient = recipient

    def process(self):
        result = self._payment.process()
        print(f"[NOTIFY] Лист для {self._recipient}: {result}, сума {self.get_amount():.2f} грн")
        return result


def demo_full_chain():
    print("=== Повний ланцюжок ===")
    payment = BasicPayment(1000)
    payment = CommissionDecorator(payment)
    payment = TaxDecorator(payment)
    payment = InsuranceDecorator(payment)
    payment = LoggingDecorator(payment)
    payment = NotificationDecorator(payment)
    print("Опис:", payment.get_description())
    print("Кінцева сума:", f"{payment.get_amount():.2f} грн")
    payment.process()

demo_full_chain()