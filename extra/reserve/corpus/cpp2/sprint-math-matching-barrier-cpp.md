---
family: corpus
slot: sprint-math-matching-barrier-cpp
language: cpp2
corpus_language: cpp
revision: 1
base: 20da0d0ada44b8f085b3f6c828faaedf331f1dbb
base_files_sha256: d4d78032134aba6442d00167ef9abae605b0e8a5e52ee12da52312143c2dd646
cases_sha256: 996e4de95a8aafa92f9979805389722ae83508acc274118b47d493b374c9cced
owned: solution.cpp
licence: AGPL-3.0-or-later
notice: extra/reserve/corpus/cpp2/sprint-math-matching-barrier-cpp.base/NOTICE.md
---
tier: beyond
PATHS: solution.cpp
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=cpp2 source=sprint-math/matching-barrier kind=spec-impl

# Maximum matching with a tight obstruction (C++)

## The task

Given a finite simple undirected graph, construct a largest possible matching and a set of vertices proving no larger matching exists.

Vertices are numbered from 0 through n−1, where 1 ≤ n ≤ 80. The second argument lists the endpoints of the edges in consecutive pairs. Edges have distinct endpoints. No unordered edge occurs twice. Isolated vertices and disconnected graphs are allowed.

Return exactly 2n integers. The first n describe a matching. Entry i is −1 if vertex i is unmatched, or the number of its mate. Each pair must be symmetric and must be an edge of the graph.

The remaining n entries describe a vertex set U. Entry n+i is 1 when i belongs to U and 0 otherwise. After removing U and its incident edges, let q be the number of connected components with an odd number of vertices. A valid submission must satisfy 2m = n + |U| − q, where m is the number of matched pairs. Return any matching and vertex set satisfying all of these conditions.

For example, a triangle with three additional vertices each adjacent only to vertex 0 admits at most two matched pairs. Taking U={0} leaves three isolated vertices and a component of size two, so n+|U|−q=4. The edges (0,3) and (1,2) attain this bound. Both the matching and its certificate are required, including when a perfect matching exists.

## Interface

Implement the following C++20 functions in `solution.cpp` within namespace `solution`.
The declarations are in `solution.hpp`. Use the standard library. The driver runs on POSIX hosts.

```cpp
std::vector<std::int64_t> fn_certify_matching(std::int64_t arg_n, std::vector<std::int64_t> arg_edges);
```

Strings contain UTF-8 bytes. Integers are signed 64-bit values.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.cpp) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from Sprint Bench original mathematics `sprint-math/matching-barrier` at `d192d6152f71` (AGPL-3.0-or-later, Sprint Bench contributors. Original problem, examples and checking code. Mathematical background: Jack Edmonds, Paths, Trees, and Flowers (1965), doi:10.4153/CJM-1965-045-4; Tutte–Berge matching min–max theorem.); see `NOTICE.md`.
