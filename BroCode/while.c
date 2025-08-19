#include <stdio.h>
#include <string.h>
#include <stdbool.h>

int main(){

    bool isRunning =true;
    char response = '\0';


    while(isRunning){
        printf("You are running\n");
        printf("Would you like to continue? (Y/N): ");
        scanf(" %c", &response);

        if(response != 'Y' && response != 'y'){
            isRunning = false;
        }
    }


//¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤

/*
    char name[50] = "";
    
    printf("Enter your name: ");
    fgets(name, sizeof(name), stdin);
    name[strlen(name)-1] = '\0';         // Must use #include <string.h> to use

    while(strlen(name) == 0){
        printf("Name cannot be empty! Please enter your name: ");
        fgets(name, sizeof(name), stdin);
        name[strlen(name)-1] = '\0'; 

    }

    printf("Hello %s\n", name);

*/


//¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤

    /* 
    int number = 0;

    do {

                printf("Enter a number smaller than 0 to exit: ");
        scanf("%d", &number);
    }while(number >= 0);
    
*/

    return 0;
}