#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(void) {
    char input[100];
    int num;

    while (1) {
        printf("Enter a number (or type 'kill' to quit): ");
        scanf("%s", input);

        // Check for "kill"
        if (strcmp(input, "kill") == 0) {
            printf("Process Killed. Goodbye!\n");
            break;
        }

        // Convert input to integer
        num = atoi(input);  // atoi = ASCII to integer
        if (num == 69) {
            printf("Noice, funny number\n");
        } else if (num < 100) {
            printf("%d is less than 100\n", num);
        } else if (num == 100) {
            printf("That's the magic number!\n");
        } else if (num == 420) {
            printf("We got a joker here\n");
        } else {
            printf("%d is greater than 100\n", num);
        }
    }

    return 0;
}