public class OrderCalculator {
	public double calculateTotalPrice(List<OrderItem> items) {
		double totalPrice = 0;
		for (OrderItem item : items) {
			totalPrice += item.getPrice() * item.getQuantity();
		}
		return totalPrice;
	}
	public double calculateDiscount(Customer customer, double totalPrice) {
		DiscountCalculator discountCalculator = new DiscountCalculator();
		return discountCalculator.calculateDiscount(customer, totalPrice);
	}
	public double calculateTax(Address address, double price) {
		TaxCalculator taxCalculator = new TaxCalculator();
		return taxCalculator.calculateTax(address, price);
	}
}