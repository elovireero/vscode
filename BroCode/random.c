#include <stdio.h>
#include <stdlib.h>
#include <time.h>

int main(){

    srand(time(NULL));

    int min = 50;
    int max = 100;

    int randomNum1 = (rand() % (max- min)) + min; 
    int randomNum2 = (rand() % (max- min)) + min; 
    int randomNum3 = (rand() % (max- min)) + min; 

    printf("%d %d %d\n", randomNum1, randomNum2, randomNum3);


    return 0;
}