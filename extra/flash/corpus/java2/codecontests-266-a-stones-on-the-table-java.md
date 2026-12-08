---
family: corpus
slot: codecontests-266-a-stones-on-the-table-java
language: java2
corpus_language: java
revision: 1
base: ee8f14ec49fea938774e472b65659276cd5af3a8
base_files_sha256: 3e24e82499c28194d1ab91dec8ed4820cdf4f1e6d68c6d1e6eba0bb15298a6b8
cases_sha256: bb78bf3cec831fb7e23710b2e675e545460063f4112762b9d6fa143cd812e668
owned: Main.java
licence: CC-BY-4.0
notice: extra/flash/corpus/java2/codecontests-266-a-stones-on-the-table-java.base/NOTICE.md
---
tier: flash
PATHS: Main.java
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=java2 source=codecontests/266-a-stones-on-the-table kind=spec-impl

# Stones on the Table (Java)

## The task

There are n stones on the table in a row, each of them can be red, green or blue. Count the minimum number of stones to take from the table so that any two neighboring stones had different colors. Stones in a row are considered neighboring if there are no other stones between them.

Input

The first line contains integer n (1 ≤ n ≤ 50) — the number of stones on the table. 

The next line contains string s, which represents the colors of the stones. We'll consider the stones in the row numbered from 1 to n from left to right. Then the i-th character s equals "R", if the i-th stone is red, "G", if it's green and "B", if it's blue.

Output

Print a single integer — the answer to the problem.

Examples

Input

3
RRG


Output

1


Input

5
RRRRR


Output

4


Input

4
BRBG


Output

0

## Interface

Write the whole program in `Main.java` (Java 21 (javac --release 21), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 266_A. Stones on the Table` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/266/A), via codeforces-or-description2code.); see `NOTICE.md`.
