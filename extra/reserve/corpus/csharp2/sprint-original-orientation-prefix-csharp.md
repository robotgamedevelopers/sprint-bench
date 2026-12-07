---
family: corpus
slot: sprint-original-orientation-prefix-csharp
language: csharp2
corpus_language: csharp
revision: 1
base: 4176feace87aed850d726c6acdbbfb81b0c83e9b
base_files_sha256: 80c34c4086ee967e39943498f041350f97a813a84f03eb36da7e2f732007d6a7
cases_sha256: 27b938e093f2719a2cbe70f22f888626018c7ed44e5f98a5fd20001858391889
owned: Program.cs
licence: CC-BY-4.0
notice: extra/reserve/corpus/csharp2/sprint-original-orientation-prefix-csharp.base/NOTICE.md
---
tier: beyond
PATHS: Program.cs
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=csharp2 source=sprint-original/orientation-prefix kind=spec-impl

# Orientation Prefix and Forced Cuts (C#)

## The task

A rail planner must permanently choose one direction for each link in an undirected network. A demand (s,t) requires a directed route from s to t. A zero-edge route is allowed when s=t. Demands arrive in a fixed order. You may inspect the whole input before deciding any directions.

Find K, the largest number of initial demands that one orientation can satisfy simultaneously. A bridge is a link whose deletion increases the number of connected components in the original undirected network. Among all orientations satisfying the first K demands, let F count the bridges directed the same way in every such orientation.

Report an obstruction W for demand K+1. If K equals Q, W is 0. If the endpoints of demand K+1 lie in different undirected connected components, W is -1. Otherwise consider bridges whose removal separates those endpoints. A route for K+1 would have to cross each such bridge from the start side to the destination side. Return the smallest 1-based input index of a bridge that all orientations satisfying the first K demands direct the opposite way. Such a bridge exists whenever this third case applies.

Input

The first line contains N M Q (1 <= N <= 100000, 0 <= M <= 100000, 1 <= Q <= 100000). The next M lines each contain the two different endpoints of a link. The graph is simple, may be disconnected, and vertices are numbered 1 through N. The final Q lines each contain s and t in that range. Repeated demands are allowed. Input order gives bridge indices from 1 through M.

Output

Print K F W as three decimal integers on one line.

## Interface

Write the whole program in `Program.cs` (C# (.NET SDK 10, console app, no packages), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 4000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from Sprint Bench original extension of Codeforces 555E `Original prefix-optimization and forced-cut certification task, motivated by Codeforces 555E (Case of Computer Network).` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/555/E), via codeforces-or-description2code. New task and original examples by Sprint Bench contributors. Source-record SHA-256 f64e0837a68e17a58434483c3918846226afa24ee0dc56ae3bfe6853cf866ccf.); see `NOTICE.md`.
