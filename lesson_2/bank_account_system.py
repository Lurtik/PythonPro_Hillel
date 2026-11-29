class BankAccount:
    def __init__(self, owner, account_number, balance=0):
        self.owner = owner
        self.account_number = account_number
        self._balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Неможливо поповнити рахунок від'ємною або нульовою сумою")
            return False
        self._balance += amount
        return True

    def withdraw(self, amount):
        if amount > self._balance:
            print("Неможливо зняти більше коштів, ніж є на рахунку")
            return False
        self._balance -= amount
        return True

    def transfer(self, other, amount):
        if other == self:
            print("Неможливо переказати кошти на той самий рахунок")
            return
        if self.withdraw(amount):
            other.deposit(amount)

    def __str__(self):
        return f"{self.owner} | №{self.account_number} | баланс: {self._balance}"

    def __eq__(self, other):
        return self.account_number == other.account_number

    def __lt__(self, other):
        return self._balance < other._balance

class SavingsAccount(BankAccount):
    def __init__(self, owner, account_number, balance=0, interest_rate=0):
        super().__init__(owner, account_number, balance)
        self.interest_rate = interest_rate  # у відсотках

    def add_interest(self):
        self._balance += self._balance * self.interest_rate / 100

class BusinessAccount:
    def __init__(self, owner, account_number, balance=0, credit_limit=0):
        super().__init__(owner, account_number, balance)
        self.credit_limit = credit_limit

    def pay(self, amount):
        if amount > self._balance + self.credit_limit:
            print("Платіж перевищує баланс і кредитний ліміт")
            return
        self._balance -= amount