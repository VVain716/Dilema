// Tit for two tats algorithm
#include <stdio.h>

int alg(int prev_actions[], int size) {
    if (size < 2) {
        return 1;
    }
    if (prev_actions[size - 2] == 0 || prev_actions[size - 1] == 0) {
        return 0;
    }
    return 1;
}