class PaymentProcessor:
	def __init__(self, user, amount):
		self.user = user
		self.amount = amount
	def process_payment(self):
		user_validator = UserValidator(self.user)
		is_valid_user, user_error = user_validator.is_valid()
		if not is_valid_user:
			return user_error
		amount_validator = AmountValidator(self.amount)
		is_valid_amount, amount_error = amount_validator.is_valid()
		if not is_valid_amount:
			return amount_error
		try:
			# Actual business logic happens here
			return f"Paid {self.amount}"
		except Exception as e:
			return str(e)
