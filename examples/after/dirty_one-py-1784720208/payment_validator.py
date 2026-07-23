class PaymentValidator:
	def __init__(self, amount):
		self.amount = amount

	def is_payment_valid(self):
		if self.amount <= 0:
			return False, "Invalid amount"
		return True, None