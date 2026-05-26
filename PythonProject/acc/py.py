class BankAccount:
    def __init__(self,name,balance=0):
        self.name=name
        self.balance=balance
    def deposit(self,amount):
        self.balance+=amount
        return f"withdraw {amount}.New balance: {self.balance}"
    def withdraw(self,amount):
        if self.balance>=amount:
            self.balance-=amount
            return f"withdraw {amount}.remaining  balance: {self.balance}"
        else:
            return ("insufficient funds")
obj=(BankAccount("Alice",1000))
obj.deposit(1000)
obj.withdraw(1)