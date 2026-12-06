---
family: corpus
slot: codecontests-1036-g-sources-and-sinks-csharp
language: csharp2
corpus_language: csharp
revision: 1
base: 2cc37497607e15b64de3cf3c0d4d86ecc4aa0029
base_files_sha256: 2e1c8e2677ed328da008ecdeaecbdd7c84c95dfd360c354bbf1b115ee948bcdb
cases_sha256: 36fda60754c92bb2008d9a3e7b44b7b3e5685e3d26964704b69e7c79f19fc8f8
owned: Program.cs
licence: CC-BY-4.0
notice: extra/pro/corpus/csharp2/codecontests-1036-g-sources-and-sinks-csharp.base/NOTICE.md
---
tier: pro
PATHS: Program.cs
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=csharp2 source=codecontests/1036-g-sources-and-sinks kind=spec-impl

# Sources and Sinks (C#)

## The task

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

Write the whole program in `Program.cs` (C# (.NET SDK 10, console app, no packages), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens, ignoring letter case.
The source's time limit is 7000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1036_G. Sources and Sinks` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1036/G), via codeforces-or-description2code.); see `NOTICE.md`.
