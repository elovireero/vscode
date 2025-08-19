#include <stdio.h>

int main(void) {
    int number;

    printf("Enter an integer: ");
    scanf("%d", &number);

    if (number == 0) {
        printf("The number is zero\n");
    } 
    else {
        if (number > 0) {
            printf("The number is positive\n");
        } else {
            printf("The number is negative\n");
        }
    }

    return 0;
}