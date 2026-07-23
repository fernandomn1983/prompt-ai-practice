class PaymentProcessor:
	def process_payment(self, user, amount):
		payment_validator = PaymentValidator(amount)
		payment_valid, payment_error = payment_validator.is_payment_valid()
		if not payment_valid:
			return payment_error

		user_validator = UserValidator(user)
		user_valid, user_error = user_validator.is_user_valid()
		if not user_valid:
			return user_error

		# Actual business logic happens here
		return f"Paid {amount}"