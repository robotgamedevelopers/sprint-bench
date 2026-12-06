// canary: sprint-corpus-fe6cf1b9-dfa4-4805-9e0f-a3bcca8b0f90
// max fill: the interface. Do not edit; implement it in 115.c.
#ifndef CARDGEN_115_H
#define CARDGEN_115_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

typedef struct { int64_t *items; size_t len; } ex_list_int;
typedef struct { ex_list_int *items; size_t len; } ex_list_list_int;

int64_t max_fill(ex_list_list_int grid, int64_t capacity);

#endif // CARDGEN_115_H
