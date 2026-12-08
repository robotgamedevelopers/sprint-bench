---
family: corpus
slot: ex-basics-monitor-rush-lua
language: lua2
corpus_language: lua
revision: 1
base: a33c5ac11653d25401d309bd7f6efd04a8063ee2
base_files_sha256: b9d9dc56bddf54261ef27adc00a277f237b8149063c3be5729a45adddd8fa944
cases_sha256: 7de25501468b5a1ec4c11cd76893599a37f0738b76aa1ae7dc8190fbd89da7e7
owned: basics_monitor_rush.lua
licence: MIT
notice: extra/flash/corpus/lua2/ex-basics-monitor-rush-lua.base/NOTICE.md
---
tier: flash
PATHS: basics_monitor_rush.lua
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lua2 source=exercism/basics-monitor-rush kind=spec-impl

# Monitor Rush (Lua)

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

Return a module table in `basics_monitor_rush.lua` with the following functions. Call each as a plain function, with positional arguments in the order shown.

- `allocate_cubicles(requests: list<int>) -> list<int>` the distinct requested cubicle numbers (each 1..65), ascending

Use Lua 5.4 with 64-bit integers. Strings and map keys are UTF-8. Lists, tuples and sets are dense 1-based sequences; maps are string-keyed tables. An absent optional is nil at the call boundary. Inside a table, use `require("tests.fn_null")` as its absent-value sentinel. Return the value as a single result.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.lua) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/ballerina `exercises/practice/basics-monitor-rush` at `42937e1df8a8` (MIT, Copyright (c) 2021 Exercism (MIT)); see `NOTICE.md`.
