#include <stdio.h>
#include <stdbool.h>

int main() {

    float price = 0;
    bool isStudent = false;
    bool isSenior = false;
    char checkStudent = '\0';
    char checkSenior = '\0';

    printf("What is the price of the ticket?: ");
    scanf("%f", &price);

    printf("Are you a student? (y/n): ");
    scanf(" %c", &checkStudent); 

    printf("Are you a senior? (y/n): ");
    scanf(" %c", &checkSenior);

    if(checkStudent == 'y'){
        isStudent = true;
    }
    if(checkSenior == 'y'){
        isSenior = true;
    }

    if(isStudent && isSenior){
        printf("You get a student and senior discount totalling 30%%\n");
        price *= 0.7;
    }
    else if(isStudent){
        printf("You get a student discount of 10%%\n");
        price *= 0.9;
    }
    else if(isSenior){
        printf("You get a senior discount of 20%%\n");
        price *= 0.8;
    }

    printf("The price of a ticket is $%.2f\n", price);

    return 0;
}