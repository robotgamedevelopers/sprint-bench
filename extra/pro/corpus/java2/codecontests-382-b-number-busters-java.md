---
family: corpus
slot: codecontests-382-b-number-busters-java
language: java2
corpus_language: java
revision: 1
base: 27e919717d63614d51db68a05154ffb8be1eb482
base_files_sha256: 97588d52d94db3d2dc4a738be240b9f23ce12c517238cfae93aa958a8ec6b7b5
cases_sha256: 3190ffa779019e10d6d8e247222f34e414ec8ec845f2066be75adb0af52ac7b1
owned: Main.java
licence: CC-BY-4.0
notice: extra/pro/corpus/java2/codecontests-382-b-number-busters-java.base/NOTICE.md
---
tier: pro
PATHS: Main.java
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=java2 source=codecontests/382-b-number-busters kind=spec-impl

# Number Busters (Java)

## The task

Arthur and Alexander are number busters. Today they've got a competition. 

Arthur took a group of four integers a, b, w, x (0 ≤ b < w, 0 < x < w) and Alexander took integer с. Arthur and Alexander use distinct approaches to number bustings. Alexander is just a regular guy. Each second, he subtracts one from his number. In other words, he performs the assignment: c = c - 1. Arthur is a sophisticated guy. Each second Arthur performs a complex operation, described as follows: if b ≥ x, perform the assignment b = b - x, if b < x, then perform two consecutive assignments a = a - 1; b = w - (x - b).

You've got numbers a, b, w, x, c. Determine when Alexander gets ahead of Arthur if both guys start performing the operations at the same time. Assume that Alexander got ahead of Arthur if c ≤ a.

Input

The first line contains integers a, b, w, x, c (1 ≤ a ≤ 2· 10^9, 1 ≤ w ≤ 1000, 0 ≤ b < w, 0 < x < w, 1 ≤ c ≤ 2· 10^9).

Output

Print a single integer — the minimum time in seconds Alexander needs to get ahead of Arthur. You can prove that the described situation always occurs within the problem's limits.

Examples

Input

4 2 3 1 6


Output

2


Input

4 2 3 1 7


Output

4


Input

1 2 3 2 6


Output

13


Input

1 1 2 1 1


Output

0

## Interface

Write the whole program in `Main.java` (Java 21 (javac --release 21), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 382_B. Number Busters` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/382/B), via codeforces-or-description2code.); see `NOTICE.md`.
