public class OrderResult {
	public String message;
	public OrderSummary summary;

	public OrderResult(String message, OrderSummary summary) {
		this.message = message;
		this.summary = summary;
	}
}