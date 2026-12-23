#Topic 5: Encapsulation (Bundling data and methods that operate on that data within a single unit)
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance  # Private attribute

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited {amount}. New balance: {self.__balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrew {amount}. New balance: {self.__balance}")
        else:
            print("Insufficient funds or invalid withdrawal amount.")

    def get_balance(self):
        return self.__balance

#Using the BankAccount class
account1 = BankAccount("Abhijeeth", 1000)
print(account1.owner)
account1.deposit(500)
account1.withdraw(200)
account1.deposit(-50)     #not allowed: amount must be positive
account1.withdraw(5000)   #not allowed: more than the balance
print(f"Final balance: {account1.get_balance()}")
#__balance is private, so we cannot read it directly from outside the class. We have to use get_balance().
try:
    print(account1.__balance)
except AttributeError:
    print("Cannot access __balance directly. Use get_balance() instead.")
