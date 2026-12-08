---
family: corpus
slot: codecontests-50-b-choosing-symbol-pairs-lobster
language: lobster2
corpus_language: lobster
revision: 2
base: 253f8049cfd109f852510bd3e25e65612b6efa93
base_files_sha256: 0966af9d8613c2a522bc26e53fd13e70758d8641a4be1aae5791cbd4e6be8f0a
cases_sha256: 79a82a49398ae1e70f25edb236f381c3f965d67260eff713d636bc49538876e6
owned: main.lobster
licence: CC-BY-4.0
notice: extra/flash/corpus/lobster2/codecontests-50-b-choosing-symbol-pairs-lobster.base/NOTICE.md
---
tier: flash
PATHS: main.lobster
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lobster2 source=codecontests/50-b-choosing-symbol-pairs kind=spec-impl

# Choosing Symbol Pairs (Lobster)

There is a given string S consisting of N symbols. Your task is to find the number of ordered pairs of integers i and j such that

1. 1 ≤ i, j ≤ N

2. S[i] = S[j], that is the i-th symbol of string S is equal to the j-th.

Input

The single input line contains S, consisting of lowercase Latin letters and digits. It is guaranteed that string S in not empty and its length does not exceed 10^5.

Output

Print a single number which represents the number of pairs i and j with the needed property. Pairs (x, y) and (y, x) should be considered different, i.e. the ordered pairs count.

Examples

Input

great10


Output

7


Input

aaaaaaaaaa


Output

100

## Interface

Write the whole program in `main.lobster` (Lobster v2026.8, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

The starter supplies `read_input_line()` for each logical row of Input. It joins the runtime’s 999-byte fragments, including an exact-length final fragment, and removes the line ending. Use the input grammar to determine how many rows to read. Print long sequences in separate calls or raise `set_print_length` before printing a single string longer than 100,000 bytes. The supplied starter can be exercised before editing with `python3 tests/check_starter_input.py`.

## Checking

Run `python3 tests/check.py`. Edit only `main.lobster`.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/50/B), via codeforces-or-description2code. See `NOTICE.md`.
