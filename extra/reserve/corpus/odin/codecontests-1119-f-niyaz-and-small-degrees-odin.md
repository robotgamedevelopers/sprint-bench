---
family: corpus
slot: codecontests-1119-f-niyaz-and-small-degrees-odin
language: odin
corpus_language: odin
revision: 1
base: 17edb0b7a4ecd13428dd79a8798927e79c263488
base_files_sha256: 0e688e886d36cf4415cf0c1f2580f9dd0529decdff802174cb7d1e8c2354971a
cases_sha256: 08ecc94eabb86580653a4c61c7cdc03c3e97af8673db5f571932a388425e352d
owned: main/main.odin
licence: CC-BY-4.0
notice: extra/reserve/corpus/odin/codecontests-1119-f-niyaz-and-small-degrees-odin.base/NOTICE.md
---
tier: pro
PATHS: main/main.odin
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=odin source=codecontests/1119-f-niyaz-and-small-degrees kind=spec-impl

# Niyaz and Small Degrees (Odin)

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

Write the whole program in `main/main.odin` (Odin dev-2026-11a, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 3000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1119_F. Niyaz and Small Degrees` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1119/F), via codeforces-or-description2code.); see `NOTICE.md`.
