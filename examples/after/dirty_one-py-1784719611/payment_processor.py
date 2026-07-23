class PaymentProcessor:
	def validate_user(self, user: object) -> bool:
		return user is not None and hasattr(user, 'is_active') and user.is_active
	def validate_amount(self, amount: float) -> bool:
		return amount > 0
	def process_payment(self, user: object, amount: float) -> str:
		if not self.validate_user(user):
			return 'No user found or inactive user'
		if not self.validate_amount(amount):
			return 'Invalid amount'
		# Actual business logic happens here
		return f'Paid {amount}'