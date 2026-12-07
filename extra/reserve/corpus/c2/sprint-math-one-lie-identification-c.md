---
family: corpus
slot: sprint-math-one-lie-identification-c
language: c2
corpus_language: c
revision: 1
base: 050f431fc2cb3a764c28aeadbe1a7f5eb5bf3df2
base_files_sha256: 698c3359b115ecdb4cdf48d8ab967ab617355bc76a9384fe5d8760abadf703ca
cases_sha256: a606bcd7d09d2d4c2c6665d751a48383a9668c9726c83d7e260a9e337f813303
owned: one_lie_identification.c
licence: AGPL-3.0-or-later
notice: extra/reserve/corpus/c2/sprint-math-one-lie-identification-c.base/NOTICE.md
---
tier: beyond
PATHS: one_lie_identification.c
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=c2 source=sprint-math/one-lie-identification kind=spec-impl

# Adaptive identification with a lie and a budget (C)

## The task

An instrument hides one fixed hypothesis numbered 0 through n−1. Test j has a binary answer. Its truthful answer for hypothesis i is bit i of masks[j]. Over the entire experiment at most one returned answer may be a lie. A test with cost zero is disabled. Every other test charges costs[j], may be chosen repeatedly, and reveals only its reported answer. Decide whether an adaptive policy can identify the hypothesis with certainty without exceeding the initial budget on any legal transcript. Return a verifiable certificate on either outcome.

Here 2 ≤ n ≤ 7, the initial budget is between 0 and 9 inclusive, and the two lists have the same length q between 1 and 8. Masks are integers from 0 through 2^n−1. Costs range from 0 through 5 inclusive. Distinct tests can have identical masks or costs.

A state is (b,C,D). The integer b is its remaining budget. Mask C contains the hypotheses consistent with zero lies so far. Mask D contains the hypotheses consistent with exactly one lie. Initially b=budget, C=2^n−1 and D=0. Let T be the hypotheses for which a test's truthful answer matches a received bit. The next C is C ∩ T. The next D is (D ∩ T) ∪ (C outside T), using the old C. Charge the chosen test's cost. Encode this state as b·2^(2n) + D·2^n + C.

The returned integer list begins with 1 for a winning policy or 0 for an impossibility counterstrategy. Following it are pairs of integers (state key, instruction), in any order, with no duplicate keys. Include exactly one pair for each reachable state that needs an instruction. Terminal states have no pair. A reachable state never needs two pairs even if multiple answer histories reach it.

For a winning policy, states with at most one possible hypothesis are terminal. Otherwise the instruction is the zero-based index of one enabled affordable test. Both possible reported answers must lead to winning continuations; a branch with no possible hypothesis is automatically terminal.

For an impossibility counterstrategy, every reachable state must retain at least two possible hypotheses. When no enabled test is affordable, the state is terminal. Otherwise the instruction is a nonnegative q-bit integer. For each enabled affordable test j the adversary will return bit j of the instruction. Include continuations for every such choice of test. Bits for unavailable tests may have either value.

The certificate has at most 1 + 2·(budget+1)·3^n integers. Each hypothesis can be absent, consistent with zero lies, or consistent with exactly one lie. All paid steps strictly reduce the remaining budget.

For example, two hypotheses separated by one test of cost 1 can be distinguished with budget 3 by repeating the test and taking a majority. With budget 2 the adversary can answer inconsistently and leave both hypotheses possible.

## Interface

Implement the functions declared in `one_lie_identification.h` in `one_lie_identification.c` (C11, compiled with `cc -std=c11`, standard library only; do not edit the header):

```c
#ifndef ONE_LIE_IDENTIFICATION_H
#define ONE_LIE_IDENTIFICATION_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

typedef struct { int64_t *items; size_t len; } ex_list_int;

ex_list_int certify_identification(int64_t n, int64_t budget, ex_list_int masks, ex_list_int costs);

#endif // ONE_LIE_IDENTIFICATION_H
```

Types: `int` is `int64_t`; a list is a struct of `items` and `len`; a map is a struct of parallel `keys` and `values` arrays and `len` (key order does not matter, keys must be distinct). Arguments are read-only. Return strings and arrays in memory you allocate (`malloc`); the caller never frees them. An empty list may have `items == NULL`. Under `-std=c11` POSIX functions such as `strdup` are not declared: use `malloc` and `memcpy`.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.c) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from Sprint Bench original mathematics `sprint-math/one-lie-identification` at `f1d04df00fb4` (AGPL-3.0-or-later, Sprint Bench contributors. Original statement, witness format, examples and checker.); see `NOTICE.md`.
