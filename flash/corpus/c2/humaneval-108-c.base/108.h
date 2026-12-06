// canary: sprint-corpus-c009b78d-b8fc-4d6f-96ae-40859312f559
// count nums: the interface. Do not edit; implement it in 108.c.
#ifndef EX_108_H
#define EX_108_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

typedef struct { int64_t *items; size_t len; } ex_list_int;

int64_t count_nums(ex_list_int arr);

#endif // EX_108_H
