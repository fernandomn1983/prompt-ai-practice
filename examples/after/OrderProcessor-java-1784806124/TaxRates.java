public class TaxRates {
	private static Map<String, Double> taxRates = new HashMap<>();
	static {
		taxRates.put("New York", 0.08875);
		taxRates.put("Los Angeles", 0.095);
	}
	public static Map<String, Double> getTaxRates() {
		return taxRates;
	}
}