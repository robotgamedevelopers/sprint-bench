// canary: sprint-corpus-ed72a95e-6011-495b-9997-5dffde32dddc
// Adaptive identification with a lie and a budget: the interface. Do not edit; implement it in one_lie_identification.c.
#ifndef ONE_LIE_IDENTIFICATION_H
#define ONE_LIE_IDENTIFICATION_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

typedef struct { int64_t *items; size_t len; } ex_list_int;

ex_list_int certify_identification(int64_t n, int64_t budget, ex_list_int masks, ex_list_int costs);

#endif // ONE_LIE_IDENTIFICATION_H
