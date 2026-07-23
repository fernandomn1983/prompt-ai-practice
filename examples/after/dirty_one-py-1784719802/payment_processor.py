class PaymentStatus:
	PAID = 'paid'
	INVALID_AMOUNT = 'invalid_amount'
	INACTIVE_USER = 'inactive_user'
	NO_USER_FOUND = 'no_user_found'

class PaymentProcessor:
	def __init__(self, user, amount):
		self.user = user
		self.amount = amount

	def is_valid_user(self) -> bool:
		return self.user is not None

	def is_active_user(self) -> bool:
		return self.user.is_active if self.user else False

	def is_valid_amount(self) -> bool:
		return self.amount > 0

	def process_payment(self) -> str:
		if not self.is_valid_user():
			return PaymentStatus.NO_USER_FOUND
		if not self.is_active_user():
			return PaymentStatus.INACTIVE_USER
		if not self.is_valid_amount():
			return PaymentStatus.INVALID_AMOUNT
		return f"Paid {self.amount}"