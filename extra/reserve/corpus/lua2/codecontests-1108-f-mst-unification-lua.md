---
family: corpus
slot: codecontests-1108-f-mst-unification-lua
language: lua2
corpus_language: lua
revision: 1
base: 219f3547f23c0976244d393c218c87ef9794a0bb
base_files_sha256: c80dbc3ca2ea852618b316c39aeaf8272068f378dd715f1887f86df1226e47fc
cases_sha256: 2c421eb2dcbe45799f8bd78d238cebca93e5c12b6d8dbb3358344a6f8d1d7124
owned: main.lua
licence: CC-BY-4.0
notice: extra/reserve/corpus/lua2/codecontests-1108-f-mst-unification-lua.base/NOTICE.md
---
tier: heavy
PATHS: main.lua
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lua2 source=codecontests/1108-f-mst-unification kind=spec-impl

# MST Unification (Lua)

You are given an undirected weighted connected graph with n vertices and m edges without loops and multiple edges.

The i-th edge is e_i = (u_i, v_i, w_i); the distance between vertices u_i and v_i along the edge e_i is w_i (1 ≤ w_i). The graph is connected, i. e. for any pair of vertices, there is at least one path between them consisting only of edges of the given graph.

A minimum spanning tree (MST) in case of positive weights is a subset of the edges of a connected weighted undirected graph that connects all the vertices together and has minimum total cost among all such subsets (total cost is the sum of costs of chosen edges).

You can modify the given graph. The only operation you can perform is the following: increase the weight of some edge by 1. You can increase the weight of each edge multiple (possibly, zero) times.

Suppose that the initial MST cost is k. Your problem is to increase weights of some edges with minimum possible number of operations in such a way that the cost of MST in the obtained graph remains k, but MST is unique (it means that there is only one way to choose MST in the obtained graph).

Your problem is to calculate the minimum number of operations required to do it.

Input

The first line of the input contains two integers n and m (1 ≤ n ≤ 2 ⋅ 10^5, n - 1 ≤ m ≤ 2 ⋅ 10^5) — the number of vertices and the number of edges in the initial graph.

The next m lines contain three integers each. The i-th line contains the description of the i-th edge e_i. It is denoted by three integers u_i, v_i and w_i (1 ≤ u_i, v_i ≤ n, u_i ≠ v_i, 1 ≤ w ≤ 10^9), where u_i and v_i are vertices connected by the i-th edge and w_i is the weight of this edge.

It is guaranteed that the given graph doesn't contain loops and multiple edges (i.e. for each i from 1 to m u_i ≠ v_i and for each unordered pair of vertices (u, v) there is at most one edge connecting this pair of vertices). It is also guaranteed that the given graph is connected.

Output

Print one integer — the minimum number of operations to unify MST of the initial graph without changing the cost of MST.

Examples

Input


8 10
1 2 1
2 3 2
2 4 5
1 4 2
6 3 3
6 1 3
3 5 2
3 7 1
4 8 1
6 2 4


Output


1


Input


4 3
2 1 3
4 3 4
2 4 1


Output


0


Input


3 3
1 2 1
2 3 2
1 3 3


Output


0


Input


3 3
1 2 1
2 3 3
1 3 3


Output


1


Input


1 0


Output


0


Input


5 6
1 2 2
2 3 1
4 5 3
2 4 2
1 4 2
1 5 3


Output


2

Note

The picture corresponding to the first example: <image>

You can, for example, increase weight of the edge (1, 6) or (6, 3) by 1 to unify MST.

The picture corresponding to the last example: <image>

You can, for example, increase weights of edges (1, 5) and (2, 4) by 1 to unify MST.

## Interface

Write the whole Lua program in `main.lua`. Read the input from standard input. Print the answer to standard output. The judge compares whitespace-separated tokens. Use only the standard library. Edit only the file listed in PATHS.

## Checking

Run `python3 tests/check.py` to check the published examples.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1108/F), via codeforces-or-description2code. See `NOTICE.md`.
