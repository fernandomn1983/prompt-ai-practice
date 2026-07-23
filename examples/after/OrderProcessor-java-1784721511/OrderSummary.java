public class OrderSummary {
	public double totalPrice;
	public double discount;
	public double tax;
	public double grandTotal;

	public OrderSummary(double totalPrice, double discount, double tax, double grandTotal) {
		this.totalPrice = totalPrice;
		this.discount = discount;
		this.tax = tax;
		this.grandTotal = grandTotal;
	}
}