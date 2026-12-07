---
family: corpus
slot: codecontests-1036-g-sources-and-sinks-lua
language: lua2
corpus_language: lua
revision: 1
base: 9e1c2c5e7a1dd16bcafae418bcd8502fb3e5fa93
base_files_sha256: 074437ba4ce0b2bc970eb126df28baeb4ba1b6defc5d4b74e3ccd2de9e1f16cc
cases_sha256: 88ec6f65378b49fbec10e8a7a2e4dd85faefc75ab5c69ec3f793300d17851ac2
owned: main.lua
licence: CC-BY-4.0
notice: extra/reserve/corpus/lua2/codecontests-1036-g-sources-and-sinks-lua.base/NOTICE.md
---
tier: pro
PATHS: main.lua
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lua2 source=codecontests/1036-g-sources-and-sinks kind=spec-impl

# Sources and Sinks (Lua)

You are given an acyclic directed graph, consisting of n vertices and m edges. The graph contains no multiple edges and no self-loops.

The vertex is called a source if it has no incoming edges. The vertex is called a sink if it has no outgoing edges. These definitions imply that some vertices can be both source and sink.

The number of sources in the given graph is equal to the number of sinks in it, and each of these numbers doesn't exceed 20.

The following algorithm is applied to the graph:

  1. if the graph has no sources and sinks then quit; 
  2. choose arbitrary source s, arbitrary sink t, add an edge from t to s to the graph and go to step 1 (that operation pops s out of sources and t out of sinks). Note that s and t may be the same vertex, then a self-loop is added. 



At the end you check if the graph becomes strongly connected (that is, any vertex is reachable from any other vertex).

Your task is to check that the graph becomes strongly connected no matter the choice of sources and sinks on the second step of the algorithm.

Input

The first line contains two integers n and m (1 ≤ n, m ≤ 10^6) — the number of vertices and the number of edges in the graph, respectively.

Each of the next m lines contains two integers v_i, u_i (1 ≤ v_i, u_i ≤ n, v_i ≠ u_i) — the description of the i-th edge of the original graph.

It is guaranteed that the number of sources and the number of sinks in the graph are the same and they don't exceed 20. It is guaranteed that the given graph contains no multiple edges. It is guaranteed that the graph contains no cycles.

Output

Print "YES" if the graph becomes strongly connected no matter the choice of sources and sinks on the second step of the algorithm. Otherwise print "NO".

Examples

Input

3 1
1 2


Output

NO


Input

3 3
1 2
1 3
2 3


Output

YES


Input

4 4
1 2
1 3
4 2
4 3


Output

YES

## Interface

Write the whole Lua program in `main.lua`. Read the input from standard input. Print the answer to standard output. The judge compares whitespace-separated tokens. Use only the standard library. Edit only the file listed in PATHS.

## Checking

Run `python3 tests/check.py` to check the published examples.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1036/G), via codeforces-or-description2code. See `NOTICE.md`.
