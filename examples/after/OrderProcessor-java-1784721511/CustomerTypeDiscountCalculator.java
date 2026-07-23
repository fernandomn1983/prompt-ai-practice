public class CustomerTypeDiscountCalculator implements DiscountCalculator {
	private String customerType;

	public CustomerTypeDiscountCalculator(String customerType) {
		this.customerType = customerType;
	}

	public double calculateDiscount(double totalPrice) {
		double discount = 0;
		if (customerType.equals("REGULAR")) {
			if (totalPrice > 100) {
				discount = totalPrice * 0.05;
			}
		} else if (customerType.equals("VIP")) {
			discount = totalPrice * 0.15;
		} else if (customerType.equals("EMPLOYEE")) {
			discount = totalPrice * 0.30;
		}
		return discount;
	}
}