#include <stdio.h>

int main(void) {
    float money, price;
    int count = 0;

    printf("How much money do you have? ");
    scanf("%f", &money);

    printf("What is the price of a disk? ");
    scanf("%f", &price);


    while (money >= price) {
        count++;
        printf("\nBuying disk %d", count);
        money -= price;
        printf("\nRemaining money: %.2f", money);
    }

    if (count == 0)
        printf("You cannot afford any disks.\n");
    else
        printf("\nYou bought %d disks.", count);
    
    return 0;
}