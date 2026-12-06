// canary: sprint-corpus-43646b3a-1aa1-4aa6-991b-174bd067c919
// Binary Search: the interface. Do not edit; implement it in binary_search.c.
#ifndef BINARY_SEARCH_H
#define BINARY_SEARCH_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

typedef struct { int64_t *items; size_t len; } ex_list_int;

// the index (from 0) of value in array, a list of distinct integers sorted in ascending order, found by binary search; an error when value is not in array
bool find(ex_list_int array, int64_t value, int64_t *out);

#endif // BINARY_SEARCH_H
