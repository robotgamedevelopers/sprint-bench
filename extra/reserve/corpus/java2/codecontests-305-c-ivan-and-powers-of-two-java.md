---
family: corpus
slot: codecontests-305-c-ivan-and-powers-of-two-java
language: java2
corpus_language: java
revision: 1
base: 3224f7e8647328533575346d8c7e90fab1de80fa
base_files_sha256: 0c8dd7362904af8736e5f7a2e42da98fa7b086d81ed55432560ca343f926af52
cases_sha256: 695dee56f0fc0d378d32c7973b9d2f63f993208a11e452ac5aaa22c4552f223a
owned: Main.java
licence: CC-BY-4.0
notice: extra/reserve/corpus/java2/codecontests-305-c-ivan-and-powers-of-two-java.base/NOTICE.md
---
tier: pro
PATHS: Main.java
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=java2 source=codecontests/305-c-ivan-and-powers-of-two kind=spec-impl

# Ivan and Powers of Two (Java)

## The task

Ivan has got an array of n non-negative integers a1, a2, ..., an. Ivan knows that the array is sorted in the non-decreasing order. 

Ivan wrote out integers 2^a1, 2^a2, ..., 2^an on a piece of paper. Now he wonders, what minimum number of integers of form 2^b (b ≥ 0) need to be added to the piece of paper so that the sum of all integers written on the paper equalled 2^v - 1 for some integer v (v ≥ 0). 

Help Ivan, find the required quantity of numbers.

Input

The first line contains integer n (1 ≤ n ≤ 10^5). The second input line contains n space-separated integers a1, a2, ..., an (0 ≤ ai ≤ 2· 10^9). It is guaranteed that a1 ≤ a2 ≤ ... ≤ an.

Output

Print a single integer — the answer to the problem.

Examples

Input

4
0 1 1 1


Output

0


Input

1
3


Output

3

Note

In the first sample you do not need to add anything, the sum of numbers already equals 23 - 1 = 7.

In the second sample you need to add numbers 20, 21, 22.

## Interface

Write the whole program in `Main.java` (Java 21 (javac --release 21), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 500 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 305_C. Ivan and Powers of Two` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/305/C), via codeforces-or-description2code.); see `NOTICE.md`.
