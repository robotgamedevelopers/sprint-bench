// canary: sprint-corpus-1ae21b18-73d4-4d42-9d6a-6ff4ddb39bdf
// Baffling Birthdays: the interface. Do not edit; implement it in baffling_birthdays.c.
#ifndef BAFFLING_BIRTHDAYS_H
#define BAFFLING_BIRTHDAYS_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

typedef struct { char **items; size_t len; } ex_list_string;

// whether at least two of the birthdates (each "YYYY-MM-DD", a valid date, never February 29) fall on the same birthday, i.e. the same month and day in any year
bool shared_birthday(ex_list_string birthdates);

// the probability, in percent (0 to 100), that at least two of group_size people (group_size >= 1) share a birthday, with 365 equally likely birthdays and no leap days: compute it exactly, 100 * (1 - (365/365) * (364/365) * ... * ((365 - group_size + 1)/365)), not by random simulation; compared to within 0.001
double estimated_probability_of_shared_birthday(int64_t group_size);

#endif // BAFFLING_BIRTHDAYS_H
