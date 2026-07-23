public class Order {
	public String customerName;
	public String customerEmail;
	public String customerType;
	public List<OrderItem> items;
	public String street;
	public String city;
	public String zipCode;

	public Order(String customerName, String customerEmail, String customerType, List<OrderItem> items, String street, String city, String zipCode) {
		this.customerName = customerName;
		this.customerEmail = customerEmail;
		this.customerType = customerType;
		this.items = items;
		this.street = street;
		this.city = city;
		this.zipCode = zipCode;
	}
}