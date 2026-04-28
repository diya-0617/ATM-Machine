from account_setup import setup_account
from menu import display_welcome, display_main_menu
from pin_manager import verify_pin
from helper import get_valid_number

def main():
    # User sets up account (PIN + initial balance)
    account, correct_pin = setup_account()
    
    # PIN verification loop
    while True:
        user_pin = get_valid_number("\nEnter your 4-digit PIN: ")
        if verify_pin(user_pin, correct_pin):
            print("PIN accepted! Welcome to your account.")
            break
        else:
            print("Wrong PIN! Access denied.")
    
    # Main ATM loop
    while True:
        display_main_menu()
        choice = get_valid_number("Enter your choice (1-4): ")
        
        if choice == 1:
            balance = account.check_balance()
            print("Your current balance is: Rs " + str(balance))
            
        elif choice == 2:
            deposit_amount = get_valid_number("Enter amount to deposit: ")
            success, result = account.deposit(deposit_amount)
            if success:
                print("Rs " + str(result) + " deposited successfully!")
                print("New balance: Rs " + str(account.check_balance()))
            else:
                print("Invalid amount! Enter positive number.")
                
        elif choice == 3:
            withdraw_amount = get_valid_number("Enter amount to withdraw: ")
            success, result = account.withdraw(withdraw_amount)
            if success:
                print("Rs " + str(result) + " withdrawn successfully!")
                print("Remaining balance: Rs " + str(account.check_balance()))
            else:
                print(result)
                
        elif choice == 4:
            print("Thank you for using Simple ATM!")
            print("Visit again!")
            break
            
        else:
            print("Invalid choice! Please select 1-4.")

if __name__ == "__main__":
    display_welcome()
    main()