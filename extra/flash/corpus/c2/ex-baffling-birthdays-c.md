---
family: corpus
slot: ex-baffling-birthdays-c
language: c2
corpus_language: c
revision: 2
base: c3fefb3dbfc4e5aef358bb81bc3d43e9bb7c3e8a
base_files_sha256: b4441dfd774712086d146aeea118b137a55da4ef9afe6a9836cf851626ae246f
cases_sha256: c11ae5048bc839d77021d7d34182d425ce2c7fdaba672766509aa9953a74dd46
owned: baffling_birthdays.c
licence: MIT
notice: extra/flash/corpus/c2/ex-baffling-birthdays-c.base/NOTICE.md
---
tier: flash
PATHS: baffling_birthdays.c
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=c2 source=exercism/baffling-birthdays kind=spec-impl

# Baffling Birthdays (C)

## The task

### Introduction

Fresh out of college, you're throwing a huge party to celebrate with friends and family.
Over 70 people have shown up, including your mildly eccentric Uncle Ted.

In one of his usual antics, he bets you £100 that at least two people in the room share the same birthday.
That sounds ridiculous — there are many more possible birthdays than there are guests, so you confidently accept.

To your astonishment, after collecting the birthdays of just 32 guests, you've already found two guests that share the same birthday.
Accepting your loss, you hand Uncle Ted his £100, but something feels off.

The next day, curiosity gets the better of you.
A quick web search leads you to the [birthday paradox][birthday-problem], which reveals that with just 23 people, the probability of a shared birthday exceeds 50%.

Ah. So _that's_ why Uncle Ted was so confident.

Determined to turn the tables, you start looking up other paradoxes; next time, _you'll_ be the one making the bets.

~~~~exercism/note
The birthday paradox is a [veridical paradox][veridical-paradox]: even though it feels wrong, it is actually true.

[veridical-paradox]: https://en.wikipedia.org/wiki/Paradox#Quine's_classification
~~~~

[birthday-problem]: https://en.wikipedia.org/wiki/Birthday_problem

### Instructions

Your task is to estimate the birthday paradox's probabilities.

To do this, you need to:

- Generate random birthdates.
- Check if a collection of randomly generated birthdates contains at least two with the same birthday.
- Estimate the probability that at least two people in a group share the same birthday for different group sizes.

~~~~exercism/note
A birthdate includes the full date of birth (year, month, and day), whereas a birthday refers only to the month and day, which repeat each year.
Two birthdates with the same month and day correspond to the same birthday.
~~~~

~~~~exercism/caution
The birthday paradox assumes that:

- There are 365 possible birthdays (no leap years).
- Each birthday is equally likely (uniform distribution).

Your implementation must follow these assumptions.
~~~~

## Interface

Implement the functions declared in `baffling_birthdays.h` in `baffling_birthdays.c` (C11, compiled with `cc -std=c11`, standard library only; do not edit the header):

```c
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
```

Types: `int` is `int64_t`; a list is a struct of `items` and `len`; a map is a struct of parallel `keys` and `values` arrays and `len` (key order does not matter, keys must be distinct). Arguments are read-only. Return strings and arrays in memory you allocate (`malloc`); the caller never frees them. An empty list may have `items == NULL`. Under `-std=c11` POSIX functions such as `strdup` are not declared: use `malloc` and `memcpy`.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.c) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/problem-specifications `exercises/baffling-birthdays` at `81954f930265` (MIT, Copyright (c) 2014, 2019, 2021 Exercism); see `NOTICE.md`.
