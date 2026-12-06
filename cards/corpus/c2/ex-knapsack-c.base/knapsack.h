// canary: sprint-corpus-cf8f7179-dd02-4a78-95c3-8eb0df0ab95b
// Knapsack: the interface. Do not edit; implement it in knapsack.c.
#ifndef KNAPSACK_H
#define KNAPSACK_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

typedef struct { int64_t *items; size_t len; } ex_list_int;

// the largest total value of a selection of items whose total weight is at most maximum_weight, each item taken at most once; item i has weight weights[i] and value values[i] (the two lists have the same length, every weight and value is positive); 0 when nothing fits
int64_t maximum_value(int64_t maximum_weight, ex_list_int weights, ex_list_int values);

#endif // KNAPSACK_H
