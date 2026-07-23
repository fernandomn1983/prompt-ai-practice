public class OrderProcessor {
	private DiscountCalculator discountCalculator;
	private TaxCalculator taxCalculator;

	public OrderProcessor(DiscountCalculator discountCalculator, TaxCalculator taxCalculator) {
		this.discountCalculator = discountCalculator;
		this.taxCalculator = taxCalculator;
	}

	public OrderResult processOrder(Order order) {
		if (order.customerName == null || order.customerEmail == null || order.street == null || order.city == null || order.zipCode == null) {
			return new OrderResult("Error: Invalid customer information.", null);
		}

		if (order.items == null || order.items.size() == 0) {
			return new OrderResult("Error: No items in order.", null);
		}

		double totalPrice = 0;
		for (OrderItem item : order.items) {
			totalPrice += item.price * item.quantity;
		}

		double discount = discountCalculator.calculateDiscount(totalPrice);
		double finalPrice = totalPrice - discount;
		double tax = taxCalculator.calculateTax(finalPrice);
		double grandTotal = finalPrice + tax;

		return new OrderResult("Order processed successfully.", new OrderSummary(totalPrice, discount, tax, grandTotal));
	}
}