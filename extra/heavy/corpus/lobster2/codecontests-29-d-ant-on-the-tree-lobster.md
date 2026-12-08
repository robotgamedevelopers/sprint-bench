---
family: corpus
slot: codecontests-29-d-ant-on-the-tree-lobster
language: lobster2
corpus_language: lobster
revision: 2
base: a8368d4e1d3bfaac9a31645e4a22ff749ef70849
base_files_sha256: a3940f00b86470f2bfc61be64d99f95274b705c05266dd75cac8e16650e41b7a
cases_sha256: 3508dd302a3fec588e92908a5566fd6b90bb839fcddf189436ab077e0585a26e
owned: main.lobster
licence: CC-BY-4.0
notice: extra/heavy/corpus/lobster2/codecontests-29-d-ant-on-the-tree-lobster.base/NOTICE.md
---
tier: pro
PATHS: main.lobster
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lobster2 source=codecontests/29-d-ant-on-the-tree kind=spec-impl

# Ant on the Tree (Lobster)

Connected undirected graph without cycles is called a tree. Trees is a class of graphs which is interesting not only for people, but for ants too.

An ant stands at the root of some tree. He sees that there are n vertexes in the tree, and they are connected by n - 1 edges so that there is a path between any pair of vertexes. A leaf is a distinct from root vertex, which is connected with exactly one other vertex.

The ant wants to visit every vertex in the tree and return to the root, passing every edge twice. In addition, he wants to visit the leaves in a specific order. You are to find some possible route of the ant.

Input

The first line contains integer n (3 ≤ n ≤ 300) — amount of vertexes in the tree. Next n - 1 lines describe edges. Each edge is described with two integers — indexes of vertexes which it connects. Each edge can be passed in any direction. Vertexes are numbered starting from 1. The root of the tree has number 1. The last line contains k integers, where k is amount of leaves in the tree. These numbers describe the order in which the leaves should be visited. It is guaranteed that each leaf appears in this order exactly once.

Output

If the required route doesn't exist, output -1. Otherwise, output 2n - 1 numbers, describing the route. Every time the ant comes to a vertex, output it's index.

Examples

Input

3
1 2
2 3
3


Output

1 2 3 2 1 

Input

6
1 2
1 3
2 4
4 5
4 6
5 6 3


Output

1 2 4 5 4 6 4 2 1 3 1 

Input

6
1 2
1 3
2 4
4 5
4 6
5 3 6


Output

-1

## Interface

Write the whole Lobster program in `main.lobster`. Read the input from standard input. Print the answer to standard output. The judge compares whitespace-separated tokens. Use only the standard library. Edit only the file listed in PATHS.

The starter supplies `read_input_line()` for each logical row of Input. It joins the runtime’s 999-byte fragments, including an exact-length final fragment, and removes the line ending. Use the input grammar to determine how many rows to read. Print long sequences in separate calls or raise `set_print_length` before printing a single string longer than 100,000 bytes. The supplied starter can be exercised before editing with `python3 tests/check_starter_input.py`.

## Checking

Run `python3 tests/check.py` to check the published examples.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/29/D), via codeforces-or-description2code. See `NOTICE.md`.
