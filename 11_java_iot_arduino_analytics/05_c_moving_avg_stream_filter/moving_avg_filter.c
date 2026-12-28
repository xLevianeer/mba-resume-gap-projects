/* C Project 05: Fixed-Window Rolling Average Edge Analytics Filter (Zero Heap Allocation) */
#include <stdio.h>
#define WIN 4

int main(void) {
    double stream[] = {120.0, 134.5, 128.0, 145.5, 160.0, 152.0};
    int n = 6;
    for (int i = WIN - 1; i < n; i++) {
        double sum = 0.0;
        for (int j = i - WIN + 1; j <= i; j++) sum += stream[j];
        printf("t=%d rolling_avg=%.2f\n", i, sum / WIN);
    }
    return 0;
}
