#include <stdio.h>
#include <stdbool.h>

// Function prototype



void hello(char name[], int age);
bool ageCheck(int age);

void hello(char name[], int age){
    printf("Hello %s\n", name);
    printf("You are %d years old\n", age);
}





int main (){

    hello("BOB", 24);

    if(ageCheck(16)){
        printf("You are old enough to work at the Krusty Krab\n");
    }
    else{
        printf("You must be 16+ to work at the Krusty Krab!\n ");
    }

    return 0;
}

bool ageCheck(int age){
    return age >= 16;
}
