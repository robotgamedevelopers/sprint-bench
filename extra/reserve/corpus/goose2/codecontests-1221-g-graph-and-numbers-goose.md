---
family: corpus
slot: codecontests-1221-g-graph-and-numbers-goose
language: goose2
corpus_language: goose
revision: 1
base: 790d6ac00e135a977490dc8865ba8bb2a4c34ed1
base_files_sha256: ee52394c56bdd01e1a06bcaefb4ffba10d6d05568ea7a32d0dbbd397e2b137a2
cases_sha256: 98999c305e03e9a3c908bf20a62de1320bf41236e08b47128e98becfec4c8912
owned: main.goose
licence: CC-BY-4.0
notice: extra/reserve/corpus/goose2/codecontests-1221-g-graph-and-numbers-goose.base/NOTICE.md
---
tier: frontier
PATHS: main.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=codecontests/1221-g-graph-and-numbers kind=spec-impl

# Graph And Numbers (Goose)

## The task

You are given an undirected graph with n vertices and m edges. You have to write a number on each vertex of this graph, each number should be either 0 or 1. After that, you write a number on each edge equal to the sum of numbers on vertices incident to that edge.

You have to choose the numbers you will write on the vertices so that there is at least one edge with 0 written on it, at least one edge with 1 and at least one edge with 2. How many ways are there to do it? Two ways to choose numbers are different if there exists at least one vertex which has different numbers written on it in these two ways.

Input

The first line contains two integers n and m (1 ≤ n ≤ 40, 0 ≤ m ≤ (n(n - 1))/(2)) — the number of vertices and the number of edges, respectively.

Then m lines follow, each line contains two numbers x_i and y_i (1 ≤ x_i, y_i ≤ n, x_i ≠ y_i) — the endpoints of the i-th edge. It is guaranteed that each pair of vertices is connected by at most one edge.

Output

Print one integer — the number of ways to write numbers on all vertices so that there exists at least one edge with 0 written on it, at least one edge with 1 and at least one edge with 2.

Examples

Input


6 5
1 2
2 3
3 4
4 5
5 1


Output


20


Input


4 4
1 2
2 3
3 4
4 1


Output


4


Input


35 29
1 2
2 3
3 1
4 1
4 2
3 4
7 8
8 9
9 10
10 7
11 12
12 13
13 14
14 15
15 16
16 17
17 18
18 19
19 20
20 21
21 22
22 23
23 24
24 25
25 26
26 27
27 28
28 29
29 30


Output


34201047040

## Interface

Write the whole program in `main.goose` (Goose v2026.2, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 3500 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1221_G. Graph And Numbers` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1221/G), via codeforces-or-description2code.); see `NOTICE.md`.
