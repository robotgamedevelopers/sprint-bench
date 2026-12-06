// canary: sprint-corpus-889aeae0-95ed-4c22-940d-d73190722ac3
// below threshold: the interface. Do not edit; implement it in 52.c.
#ifndef EX_52_H
#define EX_52_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

typedef struct { int64_t *items; size_t len; } ex_list_int;

bool below_threshold(ex_list_int l, int64_t t);

#endif // EX_52_H
