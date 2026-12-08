---
family: corpus
slot: codecontests-448-d-multiplication-table-zig
language: zig
corpus_language: zig
revision: 2
base: 3dd4de510f7e3a207816301dda768bf20b33ebdc
base_files_sha256: 297f2adf8da790aa796e23c97b54d37cb22da5f54275986568488c40dd527764
cases_sha256: 3bb713b91d3e30c5f6a5681a44d8661c4ad90e22e5127019676b31e4558453ff
owned: main.zig
licence: CC-BY-4.0
notice: extra/flash/corpus/zig/codecontests-448-d-multiplication-table-zig.base/NOTICE.md
---
tier: pro
PATHS: main.zig
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=zig source=codecontests/448-d-multiplication-table kind=spec-impl

# Multiplication Table (Zig)

## The task

Bizon the Champion isn't just charming, he also is very smart.

While some of us were learning the multiplication table, Bizon the Champion had fun in his own manner. Bizon the Champion painted an n × m multiplication table, where the element on the intersection of the i-th row and j-th column equals i·j (the rows and columns of the table are numbered starting from 1). Then he was asked: what number in the table is the k-th smallest number? Bizon the Champion always answered correctly and immediately. Can you repeat his success?

Consider the given multiplication table. If you write out all n·m numbers from the table in the non-decreasing order, then the k-th number you write out is called the k-th smallest number.

Input

The single line contains integers n, m and k (1 ≤ n, m ≤ 5·10^5; 1 ≤ k ≤ n·m).

Output

Print the k-th smallest number in a n × m multiplication table.

Examples

Input

2 2 2


Output

2


Input

2 3 4


Output

3


Input

1 10 5


Output

5

Note

A 2 × 3 multiplication table looks like this:
    
    
      
    1 2 3  
    2 4 6

## Interface

Write the whole program in `main.zig` (Zig 0.17.1, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

The starter reads the complete input into `input.items`. Its I/O context stays alive until the end of main. Short reads, including zero bytes, are permitted. `error.EndOfStream` ends the stream. The supplied starter can be exercised before editing with `python3 tests/check_starter_input.py`.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 448_D. Multiplication Table` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/448/D), via codeforces-or-description2code.); see `NOTICE.md`.
