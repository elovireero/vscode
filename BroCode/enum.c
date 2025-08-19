#include <stdio.h>

typedef enum {
    SUCCESS, FAILURE, PENDING
}Status;

void connectStatus(Status status);


int main(){

    Status status = SUCCESS;

    connectStatus(status);

    return 0;
}

void connectStatus(Status status){

    switch(status){
        case SUCCESS:
            printf("Success\n");
            break;
        case FAILURE:
            printf("Failed\n");
            break;
        case PENDING:
            printf("Wait a moment...\n");
            break;
    }
}