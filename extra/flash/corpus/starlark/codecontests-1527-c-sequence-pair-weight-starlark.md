---
family: corpus
slot: codecontests-1527-c-sequence-pair-weight-starlark
language: starlark
corpus_language: starlark
revision: 1
base: 862818cc6c18536833692e67ba668d295d0e497f
base_files_sha256: 6530bd54e0260eb2e6309166bd2baa09bd40a59cf9d614ff089fd786c65e7c81
cases_sha256: 3105ee507140e10b99ccbbe881b143a2edb05647b6f441a4f2f1b00cfeebbaf2
owned: main.star
licence: CC-BY-4.0
notice: extra/flash/corpus/starlark/codecontests-1527-c-sequence-pair-weight-starlark.base/NOTICE.md
---
tier: pro
PATHS: main.star
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=starlark source=codecontests/1527-c-sequence-pair-weight kind=spec-impl

# Sequence Pair Weight (Starlark)

## The task

The weight of a sequence is defined as the number of unordered pairs of indexes (i,j) (here i < j) with same value (a_{i} = a_{j}). For example, the weight of sequence a = [1, 1, 2, 2, 1] is 4. The set of unordered pairs of indexes with same value are (1, 2), (1, 5), (2, 5), and (3, 4).

You are given a sequence a of n integers. Print the sum of the weight of all subsegments of a. 

A sequence b is a subsegment of a sequence a if b can be obtained from a by deletion of several (possibly, zero or all) elements from the beginning and several (possibly, zero or all) elements from the end.

Input

Each test contains multiple test cases. The first line contains the number of test cases t (1 ≤ t ≤ 10^5). Description of the test cases follows.

The first line of each test case contains a single integer n (1 ≤ n ≤ 10^5).

The second line of each test case contains n integers a_1, a_2, …, a_n (1 ≤ a_i ≤ 10^9).

It is guaranteed that the sum of n over all test cases does not exceed 10^5.

Output

For each test case, print a single integer — the sum of the weight of all subsegments of a.

Example

Input


2
4
1 2 1 1
4
1 2 3 4


Output


6
0

Note

  * In test case 1, all possible subsegments of sequence [1, 2, 1, 1] having size more than 1 are: 
    1. [1, 2] having 0 valid unordered pairs; 
    2. [2, 1] having 0 valid unordered pairs; 
    3. [1, 1] having 1 valid unordered pair; 
    4. [1, 2, 1] having 1 valid unordered pairs; 
    5. [2, 1, 1] having 1 valid unordered pair; 
    6. [1, 2, 1, 1] having 3 valid unordered pairs. 
Answer is 6.
  * In test case 2, all elements of the sequence are distinct. So, there is no valid unordered pair with the same value for any subarray. Answer is 0.

## Interface

Write the whole program in `main.star` (Starlark (go.starlark.net, pinned), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) runs your program on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1527_C. Sequence Pair Weight` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1527/C), via codeforces-or-description2code.); see `NOTICE.md`.
