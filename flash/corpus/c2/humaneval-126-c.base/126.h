// canary: sprint-corpus-f1763706-c0eb-4eda-9953-221bbfd78703
// is sorted: the interface. Do not edit; implement it in 126.c.
#ifndef CARDGEN_126_H
#define CARDGEN_126_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

typedef struct { int64_t *items; size_t len; } ex_list_int;

bool is_sorted(ex_list_int lst);

#endif // CARDGEN_126_H
