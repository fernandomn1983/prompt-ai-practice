import java.util.List;

public class OrderProcessor {

    public void processOrder(String customerName, String customerEmail, String customerType, 
                             List<String> itemNames, List<Double> itemPrices, List<Integer> itemQuantities, 
                             String street, String city, String zipCode) {
        
        if (customerName != null && !customerName.isEmpty()) {
            if (itemNames != null && itemNames.size() > 0) {
                
                double totalPrice = 0;

                for (int i = 0; i < itemNames.size(); i++) {
                    double itemTotal = itemPrices.get(i) * itemQuantities.get(i);
                    totalPrice += itemTotal;
                    System.out.println("Processing item: " + itemNames.get(i) + " x" + itemQuantities.get(i));
                }

                double discount = 0;
                if (customerType.equals("REGULAR")) {
                    if (totalPrice > 100) {
                        discount = totalPrice * 0.05; // 5% discount
                    }
                } else if (customerType.equals("VIP")) {
                    discount = totalPrice * 0.15; // 15% discount
                } else if (customerType.equals("EMPLOYEE")) {
                    discount = totalPrice * 0.30; // 30% discount
                }

                double finalPrice = totalPrice - discount;

                double tax = 0;
                if (city.equalsIgnoreCase("New York")) {
                    tax = finalPrice * 0.08875;
                } else if (city.equalsIgnoreCase("Los Angeles")) {
                    tax = finalPrice * 0.095;
                } else {
                    tax = finalPrice * 0.05;
                }

                double grandTotal = finalPrice + tax;

                System.out.println("Order processed for: " + customerName);
                System.out.println("Shipping to: " + street + ", " + city + " " + zipCode);
                System.out.println("Total Price: $" + totalPrice);
                System.out.println("Discount: $" + discount);
                System.out.println("Tax: $" + tax);
                System.out.println("Grand Total: $" + grandTotal);
                
                // TODO: Move this to a notification service later
                System.out.println("Sending email to " + customerEmail + ": Your order is confirmed!");
                
            } else {
                System.out.println("Error: No items in order.");
            }
        } else {
            System.out.println("Error: Invalid customer name.");
        }
    }
}
