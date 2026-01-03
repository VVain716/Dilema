// If there are two subsequent cooperations, defect
#include <stdio.h>

int alg(int prev_actions[], int size) {
    if (size < 2) {
        return 1;
    }
    if (prev_actions[size - 1] == 1 && prev_actions[size - 2] == 1) {
        return 0;
    }
    return 1;
}