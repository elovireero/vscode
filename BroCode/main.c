#include <stdio.h>
#include <stdbool.h>

int main() {

    int age = 25;
    int year = 2025;
    float gpa = 2.58123123;
    char grade = 'A';
    char name [] = "Eero Elovirta";

    bool isOnline = true; // bool is either false (0), or true (1)

    printf("You are %d years old\n", age);
    printf("Year is %d\n", year);
    printf("Gpa is %0.2f\n", gpa);
    printf("your grade is %c\n", grade);
    printf("Hello %s\n", name);

    printf("%d\n", isOnline);

    return 0;
}