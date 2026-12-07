---
family: corpus
slot: codecontests-1328-a-divisibility-problem-gdscript
language: gdscript
corpus_language: gdscript
revision: 1
base: ccdc5ceb08b75ba6a3e80eee657a48b46a11cdee
base_files_sha256: edf3bd4aadbbc935c8210158e7f12a1782e55dc2d2b2d46d0f5ca4812334001f
cases_sha256: de236b6bf8f6f5cb418df14f397b0d7d6a73c5e59bfc7109d58e3ea2fd59c1c9
owned: main.gd
licence: CC-BY-4.0
notice: extra/reserve/corpus/gdscript/codecontests-1328-a-divisibility-problem-gdscript.base/NOTICE.md
---
tier: flash
PATHS: main.gd
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=gdscript source=codecontests/1328-a-divisibility-problem kind=spec-impl

# Divisibility Problem (GDScript)

## The task

You are given two positive integers a and b. In one move you can increase a by 1 (replace a with a+1). Your task is to find the minimum number of moves you need to do in order to make a divisible by b. It is possible, that you have to make 0 moves, as a is already divisible by b. You have to answer t independent test cases.

Input

The first line of the input contains one integer t (1 ≤ t ≤ 10^4) — the number of test cases. Then t test cases follow.

The only line of the test case contains two integers a and b (1 ≤ a, b ≤ 10^9).

Output

For each test case print the answer — the minimum number of moves you need to do in order to make a divisible by b.

Example

Input


5
10 4
13 9
100 13
123 456
92 46


Output


2
5
4
333
0

## Interface

Write the whole program in `main.gd` (GDScript (Godot 4.7.2 headless), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1328_A. Divisibility Problem` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1328/A), via codeforces-or-description2code.); see `NOTICE.md`.
