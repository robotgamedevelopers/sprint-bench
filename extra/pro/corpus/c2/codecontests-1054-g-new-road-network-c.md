---
family: corpus
slot: codecontests-1054-g-new-road-network-c
language: c2
corpus_language: c
revision: 1
base: 71333354994b5cc92df7b0a5dea4a9e5e8c82b3e
base_files_sha256: 3fc47080858b2f2e8ec00e51d8c6b569a952efc264acce444a31c6c18e874bec
cases_sha256: 879ba6ef0974cc4e03e7c8370faf72d9e70d9528ccacb8e5845bd365705fe026
owned: 1054_g_new_road_network.c
licence: CC-BY-4.0
notice: extra/pro/corpus/c2/codecontests-1054-g-new-road-network-c.base/NOTICE.md
---
tier: pro
PATHS: 1054_g_new_road_network.c
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=c2 source=codecontests/1054-g-new-road-network kind=spec-impl

# New Road Network (C)

## The task

Given a list of nonempty communities in a country, construct a connected road network with exactly n−1 undirected roads, such that every community induces a connected subtree. Citizens are numbered from 0 to n−1. Each of the m strings in communities has length n, uses only 0 and 1, and contains at least one 1. A 1 at index i means citizen i belongs to that community. Both n and m range from 1 through 2000 inclusive. Communities may repeat.

Return a list containing the two endpoints of each road consecutively, in any order or orientation. Any valid tree is accepted. If no such tree exists, return [-1]. For one citizen, a tree has zero roads, so return an empty list. Each call represents one test case.

## Interface

Implement the functions declared in `1054_g_new_road_network.h` in `1054_g_new_road_network.c` (C11, compiled with `cc -std=c11`, standard library only; do not edit the header):

```c
#ifndef CARDGEN_1054_G_NEW_ROAD_NETWORK_H
#define CARDGEN_1054_G_NEW_ROAD_NETWORK_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

typedef struct { char **items; size_t len; } ex_list_string;
typedef struct { int64_t *items; size_t len; } ex_list_int;

ex_list_int road_network(ex_list_string communities);

#endif // CARDGEN_1054_G_NEW_ROAD_NETWORK_H
```

Types: `int` is `int64_t`; a list is a struct of `items` and `len`; a map is a struct of parallel `keys` and `values` arrays and `len` (key order does not matter, keys must be distinct). Arguments are read-only. Return strings and arrays in memory you allocate (`malloc`); the caller never frees them. An empty list may have `items == NULL`. Under `-std=c11` POSIX functions such as `strdup` are not declared: use `malloc` and `memcpy`.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.c) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1054_G. New Road Network` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1054/G), via codeforces-or-description2code.); see `NOTICE.md`.
