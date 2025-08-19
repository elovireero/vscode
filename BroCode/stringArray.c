#include <stdio.h>
#include <string.h>

int main(){

    char names[3][25] = {0};
    int rows = sizeof(names) / sizeof(names[0]);

    for(int i = 0; i < rows; i++){
        printf("Enter a name: ");
        fgets(names[i], sizeof(names[i]), stdin);
        names[i][strcspn(names[i], "\n")] = '\0';
    }
    
    for(int i = 0; i < rows; i++){
        printf("%s\n", names[i]);
    }

    return 0;
}