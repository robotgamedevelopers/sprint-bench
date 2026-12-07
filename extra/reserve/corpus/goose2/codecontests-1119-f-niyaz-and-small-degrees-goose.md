---
family: corpus
slot: codecontests-1119-f-niyaz-and-small-degrees-goose
language: goose2
corpus_language: goose
revision: 1
base: c813ca8af112c03896cc5620cb581672c9fa2475
base_files_sha256: 5f1435b912442658087f0d6a78ac6e64ccffc13cffece5739fb16b9ad82ae69a
cases_sha256: 9fe19eac490ba939ebf6377fef6417260b5a2dc37d7eaf6a04ef19e6d4b4819d
owned: main.goose
licence: CC-BY-4.0
notice: extra/reserve/corpus/goose2/codecontests-1119-f-niyaz-and-small-degrees-goose.base/NOTICE.md
---
tier: frontier
PATHS: main.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=codecontests/1119-f-niyaz-and-small-degrees kind=spec-impl

# Niyaz and Small Degrees (Goose)

## The task

Niyaz has a tree with n vertices numerated from 1 to n. A tree is a connected graph without cycles.

Each edge in this tree has strictly positive integer weight. A degree of a vertex is the number of edges adjacent to this vertex.

Niyaz does not like when vertices in the tree have too large degrees. For each x from 0 to (n-1), he wants to find the smallest total weight of a set of edges to be deleted so that degrees of all vertices become at most x.

Input

The first line contains a single integer n (2 ≤ n ≤ 250 000) — the number of vertices in Niyaz's tree.

Each of the next (n - 1) lines contains three integers a, b, c (1 ≤ a, b ≤ n, 1 ≤ c ≤ 10^6) — the indices of the vertices connected by this edge and its weight, respectively. It is guaranteed that the given edges form a tree.

Output

Print n integers: for each x = 0, 1, …, (n-1) print the smallest total weight of such a set of edges that after one deletes the edges from the set, the degrees of all vertices become less than or equal to x.

Examples

Input


5
1 2 1
1 3 2
1 4 3
1 5 4


Output


10 6 3 1 0 

Input


5
1 2 1
2 3 2
3 4 5
4 5 14


Output


22 6 0 0 0 

Note

In the first example, the vertex 1 is connected with all other vertices. So for each x you should delete the (4-x) lightest edges outgoing from vertex 1, so the answers are 1+2+3+4, 1+2+3, 1+2, 1 and 0.

In the second example, for x=0 you need to delete all the edges, for x=1 you can delete two edges with weights 1 and 5, and for x ≥ 2 it is not necessary to delete edges, so the answers are 1+2+5+14, 1+5, 0, 0 and 0.

## Interface

Write the whole program in `main.goose` (Goose v2026.2, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 3000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1119_F. Niyaz and Small Degrees` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1119/F), via codeforces-or-description2code.); see `NOTICE.md`.
