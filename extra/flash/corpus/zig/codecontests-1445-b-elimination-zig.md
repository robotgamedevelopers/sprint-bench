---
family: corpus
slot: codecontests-1445-b-elimination-zig
language: zig
corpus_language: zig
revision: 2
base: e0dacef73ae84d59b602ed200c3beb447e8c55c0
base_files_sha256: f767b8421bf1c454db7d44af816db57f21306d46c6f5d4994bb56040b0a1ced2
cases_sha256: 10d897fde100e662004bddff631886be5b4526fdffaf1e6cc9bd0c3f4292713a
owned: main.zig
licence: CC-BY-4.0
notice: extra/flash/corpus/zig/codecontests-1445-b-elimination-zig.base/NOTICE.md
---
tier: flash
PATHS: main.zig
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=zig source=codecontests/1445-b-elimination kind=spec-impl

# Elimination (Zig)

## The task

There is a famous olympiad, which has more than a hundred participants. The Olympiad consists of two stages: the elimination stage, and the final stage. At least a hundred participants will advance to the final stage. The elimination stage in turn consists of two contests.

A result of the elimination stage is the total score in two contests, but, unfortunately, the jury lost the final standings and has only standings for the first and for the second contest separately. 

In each contest, the participants are ranked by their point score in non-increasing order. When two participants have a tie (earned the same score), they are ranked by their passport number (in accordance with local regulations, all passport numbers are distinct). 

In the first contest, the participant on the 100-th place scored a points. Also, the jury checked all participants from the 1-st to the 100-th place (inclusive) in the first contest and found out that all of them have at least b points in the second contest.

Similarly, for the second contest, the participant on the 100-th place has c points. And the jury checked that all the participants from the 1-st to the 100-th place (inclusive) have at least d points in the first contest.

After two contests, all participants are ranked by their total score in two contests in non-increasing order. When participants have the same total score, tie-breaking with passport numbers is used. The cutoff score to qualify to the final stage is the total score of the participant on the 100-th place.

Given integers a, b, c, d, please help the jury determine the smallest possible value of the cutoff score.

Input

You need to process t test cases.

The first line contains an integer t (1 ≤ t ≤ 3025) — the number of test cases. Then descriptions of t test cases follow.

The first line of each test case contains four integers a, b, c, d (0 ≤ a,\,b,\,c,\,d ≤ 9; d ≤ a; b ≤ c). 

One can show that for any test case satisfying the constraints above, there is at least one olympiad scenario possible.

Output

For each test case print a single integer — the smallest possible cutoff score in some olympiad scenario satisfying the given information.

Example

Input


2
1 2 2 1
4 8 9 2


Output


3
12

Note

For the first test case, consider the following olympiad scenario: there are 101 participants in the elimination stage, each having 1 point for the first contest and 2 points for the second contest. Hence the total score of the participant on the 100-th place is 3.

For the second test case, consider the following olympiad scenario: 

  * there are 50 participants with points 5 and 9 for the first and second contest respectively; 
  * 50 participants with points 4 and 8 for the first and second contest respectively; 
  * and 50 participants with points 2 and 9 for the first and second contest respectively. 

Hence the total point score of the participant on the 100-th place is 12.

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

Adapted from deepmind/code_contests `train split, problem 1445_B. Elimination` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1445/B), via codeforces-or-description2code.); see `NOTICE.md`.
