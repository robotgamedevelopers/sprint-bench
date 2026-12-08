---
family: corpus
slot: codecontests-244-b-undoubtedly-lucky-numbers-java
language: java2
corpus_language: java
revision: 1
base: 52cf5252e952d4da29d925c75ef074c9172267e3
base_files_sha256: dc9b1a8833ae3de5834b9af27724803b74b0c89ca614fdfa834c82a344af6c3f
cases_sha256: 0aef354381c27702bc2999d9f985002e1cceea244da2a93a8fa4391e0e5f64da
owned: Main.java
licence: CC-BY-4.0
notice: extra/flash/corpus/java2/codecontests-244-b-undoubtedly-lucky-numbers-java.base/NOTICE.md
---
tier: pro
PATHS: Main.java
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=java2 source=codecontests/244-b-undoubtedly-lucky-numbers kind=spec-impl

# Undoubtedly Lucky Numbers (Java)

## The task

Polycarpus loves lucky numbers. Everybody knows that lucky numbers are positive integers, whose decimal representation (without leading zeroes) contain only the lucky digits x and y. For example, if x = 4, and y = 7, then numbers 47, 744, 4 are lucky.

Let's call a positive integer a undoubtedly lucky, if there are such digits x and y (0 ≤ x, y ≤ 9), that the decimal representation of number a (without leading zeroes) contains only digits x and y.

Polycarpus has integer n. He wants to know how many positive integers that do not exceed n, are undoubtedly lucky. Help him, count this number.

Input

The first line contains a single integer n (1 ≤ n ≤ 10^9) — Polycarpus's number.

Output

Print a single integer that says, how many positive integers that do not exceed n are undoubtedly lucky.

Examples

Input

10


Output

10


Input

123


Output

113

Note

In the first test sample all numbers that do not exceed 10 are undoubtedly lucky.

In the second sample numbers 102, 103, 104, 105, 106, 107, 108, 109, 120, 123 are not undoubtedly lucky.

## Interface

Write the whole program in `Main.java` (Java 21 (javac --release 21), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 244_B. Undoubtedly Lucky Numbers` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/244/B), via codeforces-or-description2code.); see `NOTICE.md`.
