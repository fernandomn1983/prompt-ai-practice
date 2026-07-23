public class CityTaxCalculator implements TaxCalculator {
	private String city;

	public CityTaxCalculator(String city) {
		this.city = city;
	}

	public double calculateTax(double finalPrice) {
		double tax = 0;
		if (city.equalsIgnoreCase("New York")) {
			tax = finalPrice * 0.08875;
		} else if (city.equalsIgnoreCase("Los Angeles")) {
			tax = finalPrice * 0.095;
		} else {
			tax = finalPrice * 0.05;
		}
		return tax;
	}
}