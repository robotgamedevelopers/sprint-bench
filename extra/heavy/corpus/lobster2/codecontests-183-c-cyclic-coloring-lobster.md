---
family: corpus
slot: codecontests-183-c-cyclic-coloring-lobster
language: lobster2
corpus_language: lobster
revision: 1
base: 48742ff6451019219ac135d0b6a5e1e0d7572018
base_files_sha256: faeb5286c76e15775b112da77523af8bb3420b16b5e5a013ce0a7ee95feb4a4d
cases_sha256: 30ee2f3e33c8dde29e96dc8873b3ddd1a3a01402132058d95603ac75a98347fa
owned: main.lobster
licence: CC-BY-4.0
notice: extra/heavy/corpus/lobster2/codecontests-183-c-cyclic-coloring-lobster.base/NOTICE.md
---
tier: pro
PATHS: main.lobster
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lobster2 source=codecontests/183-c-cyclic-coloring kind=spec-impl

# Cyclic Coloring (Lobster)

You are given a directed graph G with n vertices and m arcs (multiple arcs and self-loops are allowed). You have to paint each vertex of the graph into one of the k (k ≤ n) colors in such way that for all arcs of the graph leading from a vertex u to vertex v, vertex v is painted with the next color of the color used to paint vertex u.

The colors are numbered cyclically 1 through k. This means that for each color i (i < k) its next color is color i + 1. In addition, the next color of color k is color 1. Note, that if k = 1, then the next color for color 1 is again color 1.

Your task is to find and print the largest possible value of k (k ≤ n) such that it's possible to color G as described above with k colors. Note that you don't necessarily use all the k colors (that is, for each color i there does not necessarily exist a vertex that is colored with color i).

Input

The first line contains two space-separated integers n and m (1 ≤ n, m ≤ 10^5), denoting the number of vertices and the number of arcs of the given digraph, respectively.

Then m lines follow, each line will contain two space-separated integers ai and bi (1 ≤ ai, bi ≤ n), which means that the i-th arc goes from vertex ai to vertex bi.

Multiple arcs and self-loops are allowed.

Output

Print a single integer — the maximum possible number of the colors that can be used to paint the digraph (i.e. k, as described in the problem statement). Note that the desired value of k must satisfy the inequality 1 ≤ k ≤ n.

Examples

Input

4 4
1 2
2 1
3 4
4 3


Output

2


Input

5 2
1 4
2 5


Output

5


Input

4 5
1 2
2 3
3 1
2 4
4 1


Output

3


Input

4 4
1 1
1 2
2 1
1 2


Output

1

Note

For the first example, with k = 2, this picture depicts the two colors (arrows denote the next color of that color).

<image>

With k = 2 a possible way to paint the graph is as follows.

<image>

It can be proven that no larger value for k exists for this test case.

For the second example, here's the picture of the k = 5 colors.

<image>

A possible coloring of the graph is:

<image>

For the third example, here's the picture of the k = 3 colors.

<image>

A possible coloring of the graph is:

<image>

## Interface

Write the whole Lobster program in `main.lobster`. Read the input from standard input. Print the answer to standard output. The judge compares whitespace-separated tokens. Use only the standard library. Edit only the file listed in PATHS.

## Checking

Run `python3 tests/check.py` to check the published examples.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/183/C), via codeforces-or-description2code. See `NOTICE.md`.
