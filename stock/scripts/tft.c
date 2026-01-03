// Tit for Tat Algorithm
#include <stdio.h>

int alg(int prev_actions[], int size) {
    if (size == 0){
        return 1;
    }
    return prev_actions[size - 1];
}