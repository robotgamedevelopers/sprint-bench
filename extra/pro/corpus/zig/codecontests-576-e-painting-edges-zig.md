---
family: corpus
slot: codecontests-576-e-painting-edges-zig
language: zig
corpus_language: zig
revision: 2
base: 8bc8b80b0af65901c26bc54eda20d6248997b686
base_files_sha256: b32ea359a45315a5eb0e179e1c89253fefd25bd1c4d4910966a2c1d7156e2fa0
cases_sha256: afb951a4c13ecd4edad7a84fb3110a7bbbcb0a7408e4aecfe8de07f00a239ce7
owned: main.zig
licence: CC-BY-4.0
notice: extra/pro/corpus/zig/codecontests-576-e-painting-edges-zig.base/NOTICE.md
---
tier: pro
PATHS: main.zig
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=zig source=codecontests/576-e-painting-edges kind=spec-impl

# Painting Edges (Zig)

## The task

Note the unusual memory limit for this problem.

You are given an undirected graph consisting of n vertices and m edges. The vertices are numbered with integers from 1 to n, the edges are numbered with integers from 1 to m. Each edge can be unpainted or be painted in one of the k colors, which are numbered with integers from 1 to k. Initially, none of the edges is painted in any of the colors.

You get queries of the form "Repaint edge ei to color ci". At any time the graph formed by the edges of the same color must be bipartite. If after the repaint this condition is violated, then the query is considered to be invalid and edge ei keeps its color. Otherwise, edge ei is repainted in color ci, and the query is considered to valid.

Recall that the graph is called bipartite if the set of its vertices can be divided into two parts so that no edge connected vertices of the same parts.

For example, suppose you are given a triangle graph, that is a graph with three vertices and edges (1, 2), (2, 3) and (3, 1). Suppose that the first two edges are painted color 1, and the third one is painted color 2. Then the query of "repaint the third edge in color 1" will be incorrect because after its execution the graph formed by the edges of color 1 will not be bipartite. On the other hand, it is possible to repaint the second edge in color 2.

You receive q queries. For each query, you should either apply it, and report that the query is valid, or report that the query is invalid.

Input

The first line contains integers n, m, k, q (2 ≤ n ≤ 5·10^5, 1 ≤ m, q ≤ 5·10^5, 1 ≤ k ≤ 50) — the number of vertices, the number of edges, the number of colors and the number of queries. 

Then follow m edges of the graph in the form ai, bi (1 ≤ ai, bi ≤ n). 

Then follow q queries of the form ei, ci (1 ≤ ei ≤ m, 1 ≤ ci ≤ k).

It is guaranteed that the graph doesn't contain multiple edges and loops.

Output

For each query print "YES" (without the quotes), if it is valid, or "NO" (without the quotes), if this query destroys the bipartivity of the graph formed by the edges of some color.

Examples

Input

3 3 2 5
1 2
2 3
1 3
1 1
2 1
3 2
3 1
2 2


Output

YES
YES
YES
NO
YES

## Interface

Write the whole program in `main.zig` (Zig 0.17.1, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 6000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

The starter reads the complete input into `input.items`. Its I/O context stays alive until the end of main. Short reads, including zero bytes, are permitted. `error.EndOfStream` ends the stream. The supplied starter can be exercised before editing with `python3 tests/check_starter_input.py`.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 576_E. Painting Edges` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/576/E), via codeforces-or-description2code.); see `NOTICE.md`.
