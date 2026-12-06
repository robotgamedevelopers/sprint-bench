// canary: sprint-corpus-d64e9ab0-ebf2-4c42-9a45-6d8b3eeb82b8
// Maximum matching with a tight obstruction: the interface. Do not edit; implement it in matching_barrier.c.
#ifndef MATCHING_BARRIER_H
#define MATCHING_BARRIER_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

typedef struct { int64_t *items; size_t len; } ex_list_int;

ex_list_int certify_matching(int64_t n, ex_list_int edges);

#endif // MATCHING_BARRIER_H
