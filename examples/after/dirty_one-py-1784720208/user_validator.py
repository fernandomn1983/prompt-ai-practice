class UserValidator:
	def __init__(self, user):
		self.user = user

	def is_user_valid(self):
		if self.user is None:
			return False, "No user found"
		if not self.user.is_active:
			return False, "Inactive user"
		return True, None