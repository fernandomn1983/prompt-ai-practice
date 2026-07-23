public class TaxCalculator {
	public double calculateTax(Address address, double price) {
		if (TaxRates.getTaxRates().containsKey(address.getCity())) {
			return price * TaxRates.getTaxRates().get(address.getCity());
		} else {
			return price * 0.05;
		}
	}
}