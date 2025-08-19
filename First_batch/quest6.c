#include <stdio.h>

int main(void) {
    float C, F;
    printf("Enter temperature in Celsius: ");
    scanf("%f", &C);
    F = C * 1.8 + 32;
    printf("Temperature in Fahrenheit: %.1f\n", F);
    return 0; 
}