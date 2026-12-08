---
family: corpus
slot: codecontests-610-a-pasha-and-stick-scala
language: scala
corpus_language: scala
revision: 1
base: e0d47fb74c9662d212c8e8204e8765b63d10f30c
base_files_sha256: 09c0fec801c8e02f1075301256e2cdd86296e5f23768098410043dd2b86f8516
cases_sha256: 546ee8475919bb40d4885fe071fa57418cf49d142849d33a272389d40e0da353
owned: main.scala
licence: CC-BY-4.0
notice: extra/flash/corpus/scala/codecontests-610-a-pasha-and-stick-scala.base/NOTICE.md
---
tier: flash
PATHS: main.scala
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=scala source=codecontests/610-a-pasha-and-stick kind=spec-impl

# Pasha and Stick (Scala)

## The task

Pasha has a wooden stick of some positive integer length n. He wants to perform exactly three cuts to get four parts of the stick. Each part must have some positive integer length and the sum of these lengths will obviously be n. 

Pasha likes rectangles but hates squares, so he wonders, how many ways are there to split a stick into four parts so that it's possible to form a rectangle using these parts, but is impossible to form a square.

Your task is to help Pasha and count the number of such ways. Two ways to cut the stick are considered distinct if there exists some integer x, such that the number of parts of length x in the first way differ from the number of parts of length x in the second way.

Input

The first line of the input contains a positive integer n (1 ≤ n ≤ 2·10^9) — the length of Pasha's stick.

Output

The output should contain a single integer — the number of ways to split Pasha's stick into four parts of positive integer length so that it's possible to make a rectangle by connecting the ends of these parts, but is impossible to form a square. 

Examples

Input

6


Output

1


Input

20


Output

4

Note

There is only one way to divide the stick in the first sample {1, 1, 2, 2}.

Four ways to divide the stick in the second sample are {1, 1, 9, 9}, {2, 2, 8, 8}, {3, 3, 7, 7} and {4, 4, 6, 6}. Note that {5, 5, 5, 5} doesn't work.

## Interface

Write the whole program in `main.scala` (Scala 3.10 (scala-cli 1.19, offline), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 610_A. Pasha and Stick` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/610/A), via codeforces-or-description2code.); see `NOTICE.md`.
