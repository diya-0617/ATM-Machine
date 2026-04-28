def get_valid_number(prompt):
    """Get valid integer input from user"""
    while True:
        user_input = input(prompt)
        if user_input.isdigit():
            return int(user_input)
        print("Invalid input! Enter only numbers.")