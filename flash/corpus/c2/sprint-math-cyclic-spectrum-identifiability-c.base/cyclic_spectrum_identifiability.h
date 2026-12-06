// canary: sprint-corpus-8c40b75b-16df-4488-901a-10c195874caa
// Identifiability from cyclic local measurements: the interface. Do not edit; implement it in cyclic_spectrum_identifiability.c.
#ifndef CYCLIC_SPECTRUM_IDENTIFIABILITY_H
#define CYCLIC_SPECTRUM_IDENTIFIABILITY_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

typedef struct { int64_t *items; size_t len; } ex_list_int;

char *cyclic_fibers(int64_t k, ex_list_int counts);

#endif // CYCLIC_SPECTRUM_IDENTIFIABILITY_H
