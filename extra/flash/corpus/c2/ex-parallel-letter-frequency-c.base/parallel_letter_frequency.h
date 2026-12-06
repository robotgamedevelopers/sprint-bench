// canary: sprint-corpus-3318262b-66d9-4623-960b-987f70c9c4e0
// Parallel Letter Frequency: the interface. Do not edit; implement it in parallel_letter_frequency.c.
#ifndef PARALLEL_LETTER_FREQUENCY_H
#define PARALLEL_LETTER_FREQUENCY_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

typedef struct { char **items; size_t len; } ex_list_string;
typedef struct { char **keys; int64_t *values; size_t len; } ex_map_int;

// how many times each letter occurs across all texts, keyed by the lower-cased letter (one character); digits, whitespace and punctuation are not letters and are not counted. The only non-ASCII characters in any case are letters with no upper/lower case distinction (such as 本 or ほ) or that are already lower case (φ, ø); each counts as itself
ex_map_int calculate_frequencies(ex_list_string texts);

#endif // PARALLEL_LETTER_FREQUENCY_H
