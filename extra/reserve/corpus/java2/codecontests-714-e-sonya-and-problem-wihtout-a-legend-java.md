---
family: corpus
slot: codecontests-714-e-sonya-and-problem-wihtout-a-legend-java
language: java2
corpus_language: java
revision: 1
base: fde723c3c15b0ec516e9837400869f1b58cd774d
base_files_sha256: df031602301a48378b04285b5d05141e1f0a2cb771bf00f4089d6462ef2290e8
cases_sha256: 44cb559e4408006bce9c92cbf8565dfafabbc737d30ebf25b4592a9c2066e616
owned: Main.java
licence: CC-BY-4.0
notice: extra/reserve/corpus/java2/codecontests-714-e-sonya-and-problem-wihtout-a-legend-java.base/NOTICE.md
---
tier: heavy
PATHS: Main.java
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=java2 source=codecontests/714-e-sonya-and-problem-wihtout-a-legend kind=spec-impl

# Sonya and Problem Wihtout a Legend (Java)

## The task

Sonya was unable to think of a story for this problem, so here comes the formal description.

You are given the array containing n positive integers. At one turn you can pick any element and increase or decrease it by 1. The goal is the make the array strictly increasing by making the minimum possible number of operations. You are allowed to change elements in any way, they can become negative or equal to 0.

Input

The first line of the input contains a single integer n (1 ≤ n ≤ 3000) — the length of the array.

Next line contains n integer ai (1 ≤ ai ≤ 10^9).

Output

Print the minimum number of operation required to make the array strictly increasing.

Examples

Input

7
2 1 5 11 5 9 11


Output

9


Input

5
5 4 3 2 1


Output

12

Note

In the first sample, the array is going to look as follows:

2 3 5 6 7 9 11

|2 - 2| + |1 - 3| + |5 - 5| + |11 - 6| + |5 - 7| + |9 - 9| + |11 - 11| = 9

And for the second sample:

1 2 3 4 5

|5 - 1| + |4 - 2| + |3 - 3| + |2 - 4| + |1 - 5| = 12

## Interface

Write the whole program in `Main.java` (Java 21 (javac --release 21), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 5000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 714_E. Sonya and Problem Wihtout a Legend` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/714/E), via codeforces-or-description2code.); see `NOTICE.md`.
