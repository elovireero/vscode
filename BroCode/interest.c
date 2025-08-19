#include <stdio.h>
#include <math.h>

int main(){
    
    double principal = 0.0;
    double rate = 0.0;
    int years = 0.0;
    int timesCompounded = 0;
    double total = 0.0; 

    printf("Compound Interest Calculator\n");

    printf("Enter the principal (pääoma) (P):");
    scanf("%lf", &principal);

    printf("Enter hte interest rate % (korkoprosentti) (r): ");
    scanf("%lf", &rate);
    rate = rate / 100;

    printf("Enter the number of years (t) (vuodet):");
    scanf("%d", &years);

    printf("Enter the number of time compunded per year (n) (kertojen määrä vuodessa): ");
    scanf("%d", &timesCompounded);

    total = principal * pow(1 + rate / timesCompounded, timesCompounded * years);
    printf("After %d years, the total (kokonaissumma) will be %.2lf€\n", years, total);
    
    return 0;
}