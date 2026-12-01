class BankAccount:
    def __init__(self, owner, account_number, balance=0):
        if balance < 0:
            raise ValueError("Початковий баланс не може бути від'ємним")
        self.owner = owner
        self.account_number = account_number
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    @staticmethod
    def _is_valid_amount(amount):
        return (isinstance(amount, (int, float))
                and not isinstance(amount, bool)
                and amount > 0)

    def deposit(self, amount):
        if not self._is_valid_amount(amount):
            print("Неможливо поповнити рахунок від'ємною або нульовою сумою")
            return False
        self._balance += amount
        return True

    def withdraw(self, amount):
        if not self._is_valid_amount(amount):
            print("Неможливо зняти від'ємну або нульову суму")
            return False
        if amount > self._balance:
            print("Неможливо зняти більше коштів, ніж є на рахунку")
            return False
        self._balance -= amount
        return True

    def transfer(self, other, amount):
        if not isinstance(other, BankAccount):
            print("Отримувач має бути банківським рахунком")
            return False
        if other == self:
            print("Неможливо переказати кошти на той самий рахунок")
            return False
        if self.withdraw(amount):
            other.deposit(amount)
            return True
        return False

    def __str__(self):
        return f"{self.owner} | №{self.account_number} | баланс: {self._balance}"

    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.account_number == other.account_number

    def __lt__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self._balance < other._balance


class SavingsAccount(BankAccount):
    def __init__(self, owner, account_number, balance=0, interest_rate=0):
        super().__init__(owner, account_number, balance)
        if interest_rate < 0:
            raise ValueError("Відсоткова ставка не може бути від'ємною")
        self.interest_rate = interest_rate  # у відсотках

    def add_interest(self):
        self._balance += self._balance * self.interest_rate / 100


class BusinessAccount(BankAccount):
    def __init__(self, owner, account_number, balance=0, credit_limit=0):
        super().__init__(owner, account_number, balance)
        if credit_limit < 0:
            raise ValueError("Кредитний ліміт не може бути від'ємним")
        self.credit_limit = credit_limit

    def pay(self, amount):
        if not self._is_valid_amount(amount):
            print("Сума платежу має бути додатною")
            return False
        if amount > self._balance + self.credit_limit:
            print("Платіж перевищує баланс і кредитний ліміт")
            return False
        self._balance -= amount
        return True
