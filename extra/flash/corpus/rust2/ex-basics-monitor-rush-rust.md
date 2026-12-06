---
family: corpus
slot: ex-basics-monitor-rush-rust
language: rust2
corpus_language: rust
revision: 1
base: 67a09e6ee31d391889a12d93ef47309a34ceee19
base_files_sha256: a6fe963f19cb1d4c5f096459fbcf34f3dd270e52eb8c3da64526d75459c8eab8
cases_sha256: 00c1fd34d58fc91f96534c446b274fdc96aba8f92698655cd0108b4670751cbf
owned: solution.rs
licence: MIT
notice: extra/flash/corpus/rust2/ex-basics-monitor-rush-rust.base/NOTICE.md
---
tier: flash
PATHS: solution.rs
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=rust2 source=exercism/basics-monitor-rush kind=spec-impl

# Monitor Rush (Rust)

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

Implement the following functions in `solution.rs` with Rust 1.98 or newer, edition 2021, using the standard library.

```rust
// the distinct requested cubicle numbers (each 1..65), ascending
pub fn allocate_cubicles(requests: Vec<i64>) -> Vec<i64>
```

Arguments and results are owned. Sets use `Vec<T>` with one entry per distinct element. Maps use `BTreeMap<String, T>`. For a fallible function, return `Err(String)` for a declared error. A panic fails the case.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.rs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/ballerina `exercises/practice/basics-monitor-rush` at `42937e1df8a8` (MIT, Copyright (c) 2021 Exercism (MIT)); see `NOTICE.md`.
