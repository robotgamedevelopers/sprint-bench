---
family: corpus
slot: codecontests-365-a-good-number-csharp
language: csharp2
corpus_language: csharp
revision: 2
base: 0ab803159d3d09d1ede698bb52b888190ad10ddd
base_files_sha256: ca71aad06ee35605d1830adf65ea8d1b97028525f6deba4c6919648eeee08994
cases_sha256: fd1d8436df1d86b355c4adbe46b8aea10b6e8b11199ce185d1835f265ef62cba
owned: Program.cs
licence: CC-BY-4.0
notice: extra/flash/corpus/csharp2/codecontests-365-a-good-number-csharp.base/NOTICE.md
---
tier: flash
PATHS: Program.cs
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=csharp2 source=codecontests/365-a-good-number kind=spec-impl

# Good Number (C#)

## The task

Let's call a number k-good if it contains all digits not exceeding k (0, ..., k). You've got a number k and an array a containing n numbers. Find out how many k-good numbers are in a (count each number every time it occurs in array a).

Input

The first line contains integers n and k (1 ≤ n ≤ 100, 0 ≤ k ≤ 9). The i-th of the following n lines contains integer ai without leading zeroes (1 ≤ ai ≤ 10^9).

Output

Print a single integer — the number of k-good numbers in a.

Examples

Input

10 6
1234560
1234560
1234560
1234560
1234560
1234560
1234560
1234560
1234560
1234560


Output

10


Input

2 1
1
10


Output

1

## Interface

Write the whole program in `Program.cs` (C# (.NET SDK 10, console app, no packages), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 365_A. Good Number` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/365/A), via codeforces-or-description2code.); see `NOTICE.md`.
