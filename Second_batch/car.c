#include <stdio.h>
#include <math.h>   // for pow()

int main() {
    double carPrice, downPayment, annualRate, taxRate;
    int loanYears;

    // --- Input section ---
    printf("Enter price of the car: ");
    scanf("%lf", &carPrice);

    printf("Enter down payment: ");
    scanf("%lf", &downPayment);

    printf("Enter annual interest rate (in %%): ");
    scanf("%lf", &annualRate);

    printf("Enter loan term (in years): ");
    scanf("%d", &loanYears);

    printf("Enter sales tax rate (in %%): ");
    scanf("%lf", &taxRate);

    // --- Calculations ---
    // Apply sales tax to the car price
    double totalPrice = carPrice * (1 + taxRate / 100.0);

    // Amount to finance after down payment
    double loanAmount = totalPrice - downPayment;
    if (loanAmount < 0) {
        loanAmount = 0; // you paid more than the car price
    }

    // Convert annual rate to monthly
    double monthlyRate = (annualRate / 100.0) / 12.0;
    int months = loanYears * 12;

    double monthlyPayment;
    if (monthlyRate > 0) {
        // Amortization formula: P = L * r * (1+r)^n / ((1+r)^n - 1)
        double numerator = loanAmount * monthlyRate * pow(1 + monthlyRate, months);
        double denominator = pow(1 + monthlyRate, months) - 1;
        monthlyPayment = numerator / denominator;
    } else {
        // No interest case (rate = 0)
        monthlyPayment = loanAmount / months;
    }

    double totalLoanPayment = monthlyPayment * months;
    double totalCost = downPayment + totalLoanPayment;

    // --- Output section ---
    printf("\n---- Car Loan Summary ----\n");
    printf("Car price (with tax): $%.2f\n", totalPrice);
    printf("Down payment:         $%.2f\n", downPayment);
    printf("Amount financed:      $%.2f\n", loanAmount);
    printf("Monthly payment:      $%.2f\n", monthlyPayment);
    printf("Total paid over loan: $%.2f\n", totalCost);
    printf("--------------------------\n");

    return 0;
}
