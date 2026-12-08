---
family: corpus
slot: codecontests-1028-a-find-square-csharp
language: csharp2
corpus_language: csharp
revision: 1
base: 75cfe4921c975d5efdf659b9a8a772694258787b
base_files_sha256: 1e5d038795432c3d8fe001da7e8c8ae3f56bdd3aa5cceab8fb4a449712c8a322
cases_sha256: c7b837384cc97f4829fb496dd7846abd5c52efda8acc005226e882c7d19cc3c8
owned: Program.cs
licence: CC-BY-4.0
notice: extra/flash/corpus/csharp2/codecontests-1028-a-find-square-csharp.base/NOTICE.md
---
tier: flash
PATHS: Program.cs
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=csharp2 source=codecontests/1028-a-find-square kind=spec-impl

# Find Square (C#)

## The task

Consider a table of size n × m, initially fully white. Rows are numbered 1 through n from top to bottom, columns 1 through m from left to right. Some square inside the table with odd side length was painted black. Find the center of this square.

Input

The first line contains two integers n and m (1 ≤ n, m ≤ 115) — the number of rows and the number of columns in the table.

The i-th of the next n lines contains a string of m characters s_{i1} s_{i2} … s_{im} (s_{ij} is 'W' for white cells and 'B' for black cells), describing the i-th row of the table.

Output

Output two integers r and c (1 ≤ r ≤ n, 1 ≤ c ≤ m) separated by a space — the row and column numbers of the center of the black square.

Examples

Input

5 6
WWBBBW
WWBBBW
WWBBBW
WWWWWW
WWWWWW


Output

2 4


Input

3 3
WWW
BWW
WWW


Output

2 1

## Interface

Write the whole program in `Program.cs` (C# (.NET SDK 10, console app, no packages), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1028_A. Find Square` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1028/A), via codeforces-or-description2code.); see `NOTICE.md`.
