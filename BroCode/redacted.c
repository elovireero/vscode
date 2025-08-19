#include <stdio.h>

int main(){

    int rows = 0;
    int colums = 0;
    char symbol = '\0';
    
    printf("Enter the number of rows: ");
    scanf("%d", &rows);

    printf("Enter the number of colums: ");
    scanf("%d", &colums);

    printf("Enter a symbol: ");
    scanf(" %c", &symbol);


    for(int i = 0; i < rows; i++){
            for(int i = 0; i < colums; i++){
                printf("%c", symbol);
            }
            printf("\n");
        
    }



    




    return 0;
}