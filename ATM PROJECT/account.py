from config import MIN_INITIAL_BALANCE

class Account:
    def __init__(self, initial_balance):
        if initial_balance >= MIN_INITIAL_BALANCE:
            self.balance = initial_balance
        else:
            self.balance = MIN_INITIAL_BALANCE
            print("Initial balance set to minimum Rs " + str(MIN_INITIAL_BALANCE))
    
    def check_balance(self):
        return self.balance
    
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return True, amount
        return False, 0
    
    def withdraw(self, amount):
        if amount > self.balance:
            return False, "Insufficient balance!"
        elif amount <= 0:
            return False, "Invalid amount! Enter positive number."
        else:
            self.balance -= amount
            return True, amount