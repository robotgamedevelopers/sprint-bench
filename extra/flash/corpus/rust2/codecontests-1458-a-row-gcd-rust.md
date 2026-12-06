---
family: corpus
slot: codecontests-1458-a-row-gcd-rust
language: rust2
corpus_language: rust
revision: 1
base: 23501a1fe5a0955ef604cfdcf66d4448cd0b334a
base_files_sha256: ea148629ddfe172d7be2e9d46ea93c4625f4909b9769ce922ac1f550d548cd8c
cases_sha256: b7b6d65b59c024b4397c26da5c3128d3bff8486df4ae898df1db584e591f517d
owned: main.rs
licence: CC-BY-4.0
notice: extra/flash/corpus/rust2/codecontests-1458-a-row-gcd-rust.base/NOTICE.md
---
tier: pro
PATHS: main.rs
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=rust2 source=codecontests/1458-a-row-gcd kind=spec-impl

# Row GCD (Rust)

## The task

You are given two positive integer sequences a_1, …, a_n and b_1, …, b_m. For each j = 1, …, m find the greatest common divisor of a_1 + b_j, …, a_n + b_j.

Input

The first line contains two integers n and m (1 ≤ n, m ≤ 2 ⋅ 10^5).

The second line contains n integers a_1, …, a_n (1 ≤ a_i ≤ 10^{18}).

The third line contains m integers b_1, …, b_m (1 ≤ b_j ≤ 10^{18}).

Output

Print m integers. The j-th of them should be equal to GCD(a_1 + b_j, …, a_n + b_j).

Example

Input


4 4
1 25 121 169
1 2 7 23


Output


2 3 8 24

## Interface

Write the whole program in `main.rs` (Rust 1.98, edition 2021 (rustc, no crates), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1458_A. Row GCD` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1458/A), via codeforces-or-description2code.); see `NOTICE.md`.
