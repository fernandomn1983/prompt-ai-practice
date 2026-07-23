public class DiscountCalculator {
	public double calculateDiscount(Customer customer, double totalPrice) {
		if (customer.getCustomerType().equals("REGULAR") && totalPrice > 100) {
			return totalPrice * 0.05;
		} else if (customer.getCustomerType().equals("VIP")) {
			return totalPrice * 0.15;
		} else if (customer.getCustomerType().equals("EMPLOYEE")) {
			return totalPrice * 0.30;
		} else {
			return 0;
		}
	}
}