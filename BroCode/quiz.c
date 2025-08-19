#include <stdio.h>
#include <ctype.h>

int main(){


    char questions[][100] = 
    {"What is the lasrgest planet in the solar system?\n",
    "What is the hottest planet?\n",
    "What planet has most moons?\n",
    "Is the Earth flat?\n"};

    char options[][100] = 
    {"A. Jupiter\nB. Saturn\nC. Uranus\nD. Neptune\n",
    "A. Venus\nB. Saturn\nC. Uranus\nD. Neptune\n",
    "A. Earth\nB. Mars\nC. Jupiter\nD. Saturn\n",
    "A. Yes\nB. No\nC. My brain is a square\nD. Unga bunga\n"};

    char answerKey[] = {'A', 'A', 'D', 'B'};

    int questionCount = sizeof(questions) / sizeof(questions[0]);

    char guess = '\0';
    int score = 0;
    int max = 25 * questionCount;

    printf("Quiz time cunt!\n");

    for(int i = 0; i < questionCount; i++){
            printf("%s\n", questions[i]);
            printf("%s\n", options[i]);
            printf("\nEnter your answer: ");
            scanf(" %c", &guess);

            guess = toupper(guess);

            if(guess == answerKey[i]){
                printf("Correct!\n");
                score += 25;

            }
            else{
                printf("Wrong :(\na");
            }
    }
    printf("\nYour score is %d out of %d\n", score, max );

    return 0;
}