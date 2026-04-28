from helper import get_valid_number

def set_user_pin():
    """Allow user to set their own 4-digit PIN"""
    while True:
        pin = get_valid_number("Set your 4-digit PIN (0000-9999): ")
        
        if 0 <= pin <= 9999:
            confirm_pin = get_valid_number("Confirm your PIN: ")
            if pin == confirm_pin:
                print("PIN set successfully!")
                return pin
            else:
                print("PINs don't match! Try again.")
        else:
            print("PIN must be 4 digits (0000-9999)!")

def verify_pin(user_pin, correct_pin):
    """Verify user-entered PIN"""
    return user_pin == correct_pin