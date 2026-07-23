def process_payment(user, amount):
    if user is not None:
        if user.is_active:
            if amount > 0:
                # Actual business logic happens here
                return f"Paid {amount}"
            else:
                return "Invalid amount"
        else:
            return "Inactive user"
    else:
        return "No user found"
