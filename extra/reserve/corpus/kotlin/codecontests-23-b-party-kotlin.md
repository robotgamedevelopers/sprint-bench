---
family: corpus
slot: codecontests-23-b-party-kotlin
language: kotlin
corpus_language: kotlin
revision: 1
base: 1d2a0c344d481d2a2b420941773dd665c74af0c5
base_files_sha256: 68ba56a619955c1a20b479f8de5ffafd1fd9593c8c0dabf7a941df2262bd815d
cases_sha256: 604d630bb82e668cc4ee860f9292cf21a0a7a7a2cde7e71c0c1297897c754987
owned: main.kt
licence: CC-BY-4.0
notice: extra/reserve/corpus/kotlin/codecontests-23-b-party-kotlin.base/NOTICE.md
---
tier: pro
PATHS: main.kt
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=kotlin source=codecontests/23-b-party kind=spec-impl

# Party (Kotlin)

## The task

n people came to a party. Then those, who had no friends among people at the party, left. Then those, who had exactly 1 friend among those who stayed, left as well. Then those, who had exactly 2, 3, ..., n - 1 friends among those who stayed by the moment of their leaving, did the same.

What is the maximum amount of people that could stay at the party in the end? 

Input

The first input line contains one number t — amount of tests (1 ≤ t ≤ 10^5). Each of the following t lines contains one integer number n (1 ≤ n ≤ 10^5).

Output

For each test output in a separate line one number — the maximum amount of people that could stay in the end.

Examples

Input

1
3


Output

1

## Interface

Write the whole program in `main.kt` (Kotlin 2.4 (JVM 21), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 23_B. Party` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/23/B), via codeforces-or-description2code.); see `NOTICE.md`.
