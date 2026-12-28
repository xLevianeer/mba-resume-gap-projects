// Java Project 01: SaaS Unit Economics Calculator (LTV, CAC Payback, NRR)
public class UnitEconomicsCalculator {
    public static double computeLtv(double arpuMonthly, double grossMargin, double annualChurn) {
        return (arpuMonthly * 12.0 * grossMargin) / annualChurn;
    }
    public static double computePaybackMonths(double cac, double arpuMonthly, double grossMargin) {
        return cac / (arpuMonthly * grossMargin);
    }
    public static void main(String[] args) {
        double ltv = computeLtv(61.27, 0.75, 0.24);
        double pb = computePaybackMonths(420.0, 61.27, 0.75);
        System.out.printf("LTV: $%.2f | CAC Payback: %.1f months | LTV:CAC: %.2fx%n", ltv, pb, ltv / 420.0);
    }
}
