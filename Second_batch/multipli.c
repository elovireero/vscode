#include <stdio.h>

int main() {
    int number, i = 1;

    printf("Enter a number: ");
    scanf("%d", &number);

    while (i <= 10) {
        printf("%d * %d = %d\n", i, number, i * number);
        i++;
    }

    return 0;
}