---
family: corpus
slot: codecontests-1392-i-kevin-and-grid-csharp
language: csharp2
corpus_language: csharp
revision: 1
base: ce7464166df586a3e42440e951eab8a7c3143446
base_files_sha256: 885670c848df4cf5cda853eb048e892a9db3a07de4d5f51514b6f7e6e07d4cc5
cases_sha256: d165e49213a0979c5d50e2a1e46e2f9ff55ef72fe2852cd89e2923d7338fb543
owned: Program.cs
licence: CC-BY-4.0
notice: extra/reserve/corpus/csharp2/codecontests-1392-i-kevin-and-grid-csharp.base/NOTICE.md
---
tier: pro
PATHS: Program.cs
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=csharp2 source=codecontests/1392-i-kevin-and-grid kind=spec-impl

# Kevin and Grid (C#)

## The task

As Kevin is in BigMan's house, suddenly a trap sends him onto a grid with n rows and m columns.

BigMan's trap is configured by two arrays: an array a_1,a_2,…,a_n and an array b_1,b_2,…,b_m.

In the i-th row there is a heater which heats the row by a_i degrees, and in the j-th column there is a heater which heats the column by b_j degrees, so that the temperature of cell (i,j) is a_i+b_j.

Fortunately, Kevin has a suit with one parameter x and two modes:

  * heat resistance. In this mode suit can stand all temperatures greater or equal to x, but freezes as soon as reaches a cell with temperature less than x. 
  * cold resistance. In this mode suit can stand all temperatures less than x, but will burn as soon as reaches a cell with temperature at least x.



Once Kevin lands on a cell the suit automatically turns to cold resistance mode if the cell has temperature less than x, or to heat resistance mode otherwise, and cannot change after that.

We say that two cells are adjacent if they share an edge.

Let a path be a sequence c_1,c_2,…,c_k of cells such that c_i and c_{i+1} are adjacent for 1 ≤ i ≤ k-1.

We say that two cells are connected if there is a path between the two cells consisting only of cells that Kevin can step on.

A connected component is a maximal set of pairwise connected cells.

We say that a connected component is good if Kevin can escape the grid starting from it — when it contains at least one border cell of the grid, and that it's bad otherwise.

To evaluate the situation, Kevin gives a score of 1 to each good component and a score of 2 for each bad component.

The final score will be the difference between the total score of components with temperatures bigger than or equal to x and the score of components with temperatures smaller than x.

There are q possible values of x that Kevin can use, and for each of them Kevin wants to know the final score.

Help Kevin defeat BigMan!

Input

The first line contains three integers n,m,q (1 ≤ n,m,q ≤ 10^5) – the number of rows, columns, and the number of possible values for x respectively.

The second line contains n integers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 10^5).

The third line contains m integers b_1, b_2, ..., b_m (1 ≤ b_i ≤ 10^5).

Each of the next q lines contains one integer x (1 ≤ x ≤ 2 ⋅ 10^5).

Output

Output q lines, in the i-th line output the answer for the i-th possible value of x from the input.

Examples

Input


5 5 1
1 3 2 3 1
1 3 2 3 1
5


Output


-1


Input


3 3 2
1 2 2
2 1 2
3
4


Output


0
1

Note

In the first example, the score for components with temperature smaller than 5 is 1+2, and the score for components with temperature at least 5 is 2. Thus, the final score is 2-3=-1.

## Interface

Write the whole program in `Program.cs` (C# (.NET SDK 10, console app, no packages), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1392_I. Kevin and Grid` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1392/I), via codeforces-or-description2code.); see `NOTICE.md`.
