# Name: Shailesh Kumar Gupta
# Roll Number: RU-25-11326
# Unit: 3
# Question Number: 3.1

class BankAccount:
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, number):
        self._account_number = number
        self.__balance = 0
        self.history = []
        BankAccount.total_accounts += 1

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append(f"Deposit: {amount}")
            return True
        return False

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            self.history.append(f"Withdrawal: {amount}")
            return True
        return False

    def transfer(self, other, amount):
        if other is not self and self.withdraw(amount):
            other.deposit(amount)
            self.history.append(f"Transfer to {other._account_number}: {amount}")
            return True
        return False

    def display(self):
        print("Account:", self._account_number)
        print("Balance:", self.__balance)
        print("History:", self.history)

    @classmethod
    def update_interest(cls, rate):
        cls.interest_rate = rate

    @staticmethod
    def validate(number):
        return number.isdigit() and len(number) == 6

accounts = {}

while True:
    print("\n1.Create 2.Deposit 3.Withdraw 4.Transfer")
    print("5.Display 6.Interest 7.Exit")
    c = input("Choice: ")

    if c == "7":
        break

    if c == "6":
        BankAccount.update_interest(float(input("New rate: ")))
        print("Interest Rate:", BankAccount.interest_rate)
        continue

    if c not in ("1","2","3","4","5"):
        print("Invalid choice")
        continue

    n = input("Account Number: ")

    if c == "1":
        if BankAccount.validate(n) and n not in accounts:
            accounts[n] = BankAccount(n)
            print("Account Created")
        else:
            print("Invalid or Duplicate Account")
        continue

    if n not in accounts:
        print("Account Not Found")
        continue

    a = accounts[n]

    if c == "2":
        print("Success" if a.deposit(float(input("Amount: "))) else "Failed")
    elif c == "3":
        print("Success" if a.withdraw(float(input("Amount: "))) else "Insufficient Balance or Invalid Amount")
    elif c == "4":
        target = input("Receiver Account: ")
        amount = float(input("Amount: "))
        print("Success" if target in accounts and a.transfer(accounts[target], amount) else "Transfer Failed")
    elif c == "5":
        a.display()

print("Total Accounts:", BankAccount.total_accounts)
