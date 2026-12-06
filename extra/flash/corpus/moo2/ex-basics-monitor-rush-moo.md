---
family: corpus
slot: ex-basics-monitor-rush-moo
language: moo2
corpus_language: moo
revision: 1
base: c7e1471790af71d8c667916c8bb3e71c8e9d7924
base_files_sha256: 71872c6ce943f92ee70d446af24a1bc25267190eb374512479b60377461b4877
cases_sha256: 1fb316085a082b4a3b41a28075ce7592d59d64ad9794d3b061c60deeda40d56e
owned: solution.moo
licence: MIT
notice: extra/flash/corpus/moo2/ex-basics-monitor-rush-moo.base/NOTICE.md
---
tier: flash
PATHS: solution.moo
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=moo2 source=exercism/basics-monitor-rush kind=spec-impl

# Monitor Rush (Moo)

## The task

### Monitor Rush

You are an employee of a software company called ABC Corp with 97 employees. A newly rented office
space, however, only has 65 cubicles. Every employee wants to work in the new office because each
cubicle has state-of-the-art monitors. The HR department is overwhelmed with such requests and came
up with a cubicle allocation system with the help of its digital operations team.

They assigned a number to each cubicle from 1 to 65. Employees who want to work in the new office
must send allocation requests for cubicles by 7:30 AM every weekday. An employee can only send one
allocation request. Each such request can contain only one cubicle number.

### Problem Statement

The HR department takes the following actions for each cubicle allocation request:

- If the requested cubicle is available, assign it to the requester.
- If the requested cubicle is already assigned, reject the request.

You are the digital operations team member responsible for automating this allocation process.
Write `allocate_cubicles(requests)`: `requests` is a list of integers holding all employee requests
submitted by 7:30 AM, each one a cubicle number. Return the list of the numbers of the allocated
cubicles, sorted in ascending order.

### Constraints

- 0 <= number of requests <= 97
- Each request is between 1 and 65, inclusive

### Example 1

- Input: `65 1 56`
- Output: `1 56 65`

### Example 2

- Input: `5 6 18 56 18 8 1`
- Output: `1 5 6 8 18 56`
- Explanation: There are two requests for cubicle number 18

## Interface

Implement the following functions in the table returned by `solution.moo` (Moo 1.3).

```luau
type Integer = number | string
solution["allocate_cubicles"] = function(arg_requests: {Integer}): {Integer}
```

Use a native integral number for magnitudes up to 140737488355327 and a canonical decimal string for larger signed 64-bit magnitudes. Strings are UTF-8 byte strings. Lists and sets are dense one-based arrays; set elements must be unique. Maps use string keys. A tuple uses fields v1, v2, and so on. An optional is {} for absent or {value=x} for present.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.moo) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/ballerina `exercises/practice/basics-monitor-rush` at `42937e1df8a8` (MIT, Copyright (c) 2021 Exercism (MIT)); see `NOTICE.md`.
