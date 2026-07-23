public class OrderProcessor {
	public void processOrder(Customer customer, List<OrderItem> items, Address address) {
		OrderCalculator orderCalculator = new OrderCalculator();
		double totalPrice = orderCalculator.calculateTotalPrice(items);
		double discount = orderCalculator.calculateDiscount(customer, totalPrice);
		double tax = orderCalculator.calculateTax(address, totalPrice - discount);
		double grandTotal = totalPrice - discount + tax;
		EmailSender emailSender = new EmailSender();
		emailSender.sendOrderConfirmationEmail(customer.getEmail(), grandTotal);
		System.out.println("Order processed for: " + customer.getName());
		System.out.println("Shipping to: " + address.getStreet() + ", " + address.getCity() + " " + address.getZipCode());
		System.out.println("Total Price: $" + totalPrice);
		System.out.println("Discount: $" + discount);
		System.out.println("Tax: $" + tax);
		System.out.println("Grand Total: $" + grandTotal);
	}
}