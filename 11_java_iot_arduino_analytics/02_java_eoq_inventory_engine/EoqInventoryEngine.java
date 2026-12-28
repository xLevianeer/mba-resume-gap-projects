// Java Project 02: EOQ & Reorder Point Decision Engine
public class EoqInventoryEngine {
    public static double eoq(double annualDemand, double orderCost, double holdingCostPerUnit) {
        return Math.sqrt((2.0 * annualDemand * orderCost) / holdingCostPerUnit);
    }
    public static double reorderPoint(double dailyDemand, double leadDays, double z, double sigmaDL) {
        return dailyDemand * leadDays + z * sigmaDL;
    }
    public static void main(String[] args) {
        System.out.printf("EOQ: %.1f units | ROP (95%% SL): %.1f units%n", eoq(6440, 45, 50.79 * 0.22), reorderPoint(17.64, 3.96, 1.645, 42.3));
    }
}
