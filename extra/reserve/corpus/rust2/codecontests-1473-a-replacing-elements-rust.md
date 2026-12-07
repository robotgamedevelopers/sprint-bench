---
family: corpus
slot: codecontests-1473-a-replacing-elements-rust
language: rust2
corpus_language: rust
revision: 1
base: a25d5a9700eb8c7c01f8a1cf0e9139c6dbf9b8e1
base_files_sha256: 4aa1db450655a62bc0da9c7717484f7a4a319c37d7849618ece09a3092c2a109
cases_sha256: ef6a6a6809e1eba56263a1f9bf9c414fca579f1379b0c5792a937eadbdd7bb73
owned: main.rs
licence: CC-BY-4.0
notice: extra/reserve/corpus/rust2/codecontests-1473-a-replacing-elements-rust.base/NOTICE.md
---
tier: flash
PATHS: main.rs
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=rust2 source=codecontests/1473-a-replacing-elements kind=spec-impl

# Replacing Elements (Rust)

## The task

You have an array a_1, a_2, ..., a_n. All a_i are positive integers.

In one step you can choose three distinct indices i, j, and k (i ≠ j; i ≠ k; j ≠ k) and assign the sum of a_j and a_k to a_i, i. e. make a_i = a_j + a_k.

Can you make all a_i lower or equal to d using the operation above any number of times (possibly, zero)?

Input

The first line contains a single integer t (1 ≤ t ≤ 2000) — the number of test cases.

The first line of each test case contains two integers n and d (3 ≤ n ≤ 100; 1 ≤ d ≤ 100) — the number of elements in the array a and the value d.

The second line contains n integers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 100) — the array a.

Output

For each test case, print YES, if it's possible to make all elements a_i less or equal than d using the operation above. Otherwise, print NO.

You may print each letter in any case (for example, YES, Yes, yes, yEs will all be recognized as positive answer).

Example

Input


3
5 3
2 3 2 5 4
3 4
2 4 4
5 4
2 1 5 3 6


Output


NO
YES
YES

Note

In the first test case, we can prove that we can't make all a_i ≤ 3.

In the second test case, all a_i are already less or equal than d = 4.

In the third test case, we can, for example, choose i = 5, j = 1, k = 2 and make a_5 = a_1 + a_2 = 2 + 1 = 3. Array a will become [2, 1, 5, 3, 3].

After that we can make a_3 = a_5 + a_2 = 3 + 1 = 4. Array will become [2, 1, 4, 3, 3] and all elements are less or equal than d = 4.

## Interface

Write the whole program in `main.rs` (Rust 1.98, edition 2021 (rustc, no crates), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens, ignoring letter case.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1473_A. Replacing Elements` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1473/A), via codeforces-or-description2code.); see `NOTICE.md`.
