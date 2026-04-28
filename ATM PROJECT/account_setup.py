from config import MIN_INITIAL_BALANCE
from pin_manager import set_user_pin
from account import Account
from helper import get_valid_number

def setup_account():
    """Handle PIN and initial balance setup"""
    print("\n=== Account Setup ===")
    
    # Set PIN
    correct_pin = set_user_pin()
    
    # Set initial balance
    while True:
        initial_balance = get_valid_number("Set your initial balance (minimum Rs " + str(MIN_INITIAL_BALANCE) + "): ")
        
        if initial_balance >= MIN_INITIAL_BALANCE:
            print("Account created with initial balance: Rs " + str(initial_balance))
            account = Account(initial_balance)
            return account, correct_pin
        else:
            print("Initial balance must be at least Rs " + str(MIN_INITIAL_BALANCE) + "!")