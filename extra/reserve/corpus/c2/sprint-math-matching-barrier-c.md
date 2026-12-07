---
family: corpus
slot: sprint-math-matching-barrier-c
language: c2
corpus_language: c
revision: 1
base: dbd26b374678296ce0acd0166a7c866a84857f46
base_files_sha256: 0a68283bc1e863fb23ec0073ba0543f6ff057fa65c7ffcc646d814ddc03f503e
cases_sha256: 95bdd3d58bfe79a01fe11de0065110bca001964732346aa5975336d84c2e9a03
owned: matching_barrier.c
licence: AGPL-3.0-or-later
notice: extra/reserve/corpus/c2/sprint-math-matching-barrier-c.base/NOTICE.md
---
tier: beyond
PATHS: matching_barrier.c
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=c2 source=sprint-math/matching-barrier kind=spec-impl

# Maximum matching with a tight obstruction (C)

## The task

Given a finite simple undirected graph, construct a largest possible matching and a set of vertices proving no larger matching exists.

Vertices are numbered from 0 through n−1, where 1 ≤ n ≤ 80. The second argument lists the endpoints of the edges in consecutive pairs. Edges have distinct endpoints. No unordered edge occurs twice. Isolated vertices and disconnected graphs are allowed.

Return exactly 2n integers. The first n describe a matching. Entry i is −1 if vertex i is unmatched, or the number of its mate. Each pair must be symmetric and must be an edge of the graph.

The remaining n entries describe a vertex set U. Entry n+i is 1 when i belongs to U and 0 otherwise. After removing U and its incident edges, let q be the number of connected components with an odd number of vertices. A valid submission must satisfy 2m = n + |U| − q, where m is the number of matched pairs. Return any matching and vertex set satisfying all of these conditions.

For example, a triangle with three additional vertices each adjacent only to vertex 0 admits at most two matched pairs. Taking U={0} leaves three isolated vertices and a component of size two, so n+|U|−q=4. The edges (0,3) and (1,2) attain this bound. Both the matching and its certificate are required, including when a perfect matching exists.

## Interface

Implement the functions declared in `matching_barrier.h` in `matching_barrier.c` (C11, compiled with `cc -std=c11`, standard library only; do not edit the header):

```c
#ifndef MATCHING_BARRIER_H
#define MATCHING_BARRIER_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

typedef struct { int64_t *items; size_t len; } ex_list_int;

ex_list_int certify_matching(int64_t n, ex_list_int edges);

#endif // MATCHING_BARRIER_H
```

Types: `int` is `int64_t`; a list is a struct of `items` and `len`; a map is a struct of parallel `keys` and `values` arrays and `len` (key order does not matter, keys must be distinct). Arguments are read-only. Return strings and arrays in memory you allocate (`malloc`); the caller never frees them. An empty list may have `items == NULL`. Under `-std=c11` POSIX functions such as `strdup` are not declared: use `malloc` and `memcpy`.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.c) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from Sprint Bench original mathematics `sprint-math/matching-barrier` at `d192d6152f71` (AGPL-3.0-or-later, Sprint Bench contributors. Original problem, examples and checking code. Mathematical background: Jack Edmonds, Paths, Trees, and Flowers (1965), doi:10.4153/CJM-1965-045-4; Tutte–Berge matching min–max theorem.); see `NOTICE.md`.
