// Randomly selects an action
#include <stdlib.h>
#include <stdio.h>
#include <time.h>
int alg(int prev_actions[], int size) {
    static int seeded = 0;
    if (!seeded) {
        srand(time(NULL));
        seeded = 1;
    }
    return rand() % 2;
}