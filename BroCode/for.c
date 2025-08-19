#include <stdio.h>
#include <unistd.h> // Linux exclusive, in Windows use <windows.h>

int main(){

    int i;
    for(i = 1; i < 10; i++){
        sleep(1);
        printf("alfa%d\n", i);
    }
    if(i == 10){
        printf("Surprise mothafucka\n");
    }

    return 0;
}