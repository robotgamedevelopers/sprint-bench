---
family: corpus
slot: sprint-math-matching-barrier-zig
language: zig
corpus_language: zig
revision: 1
base: c8523a836a32675e9f1af9296e94210423a8a1dd
base_files_sha256: 31e7e420155d3524561dd97d4e5ea13c04132e3d05234c16d99d102890f8ce83
cases_sha256: 5b31d76916eef8a66e46b1f050f1d516ad4d12e94ee83a6af1b988824adf7127
owned: solution.zig
licence: AGPL-3.0-or-later
notice: extra/reserve/corpus/zig/sprint-math-matching-barrier-zig.base/NOTICE.md
---
tier: beyond
PATHS: solution.zig
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=zig source=sprint-math/matching-barrier kind=spec-impl

# Maximum matching with a tight obstruction (Zig)

## The task

Given a finite simple undirected graph, construct a largest possible matching and a set of vertices proving no larger matching exists.

Vertices are numbered from 0 through n−1, where 1 ≤ n ≤ 80. The second argument lists the endpoints of the edges in consecutive pairs. Edges have distinct endpoints. No unordered edge occurs twice. Isolated vertices and disconnected graphs are allowed.

Return exactly 2n integers. The first n describe a matching. Entry i is −1 if vertex i is unmatched, or the number of its mate. Each pair must be symmetric and must be an edge of the graph.

The remaining n entries describe a vertex set U. Entry n+i is 1 when i belongs to U and 0 otherwise. After removing U and its incident edges, let q be the number of connected components with an odd number of vertices. A valid submission must satisfy 2m = n + |U| − q, where m is the number of matched pairs. Return any matching and vertex set satisfying all of these conditions.

For example, a triangle with three additional vertices each adjacent only to vertex 0 admits at most two matched pairs. Taking U={0} leaves three isolated vertices and a component of size two, so n+|U|−q=4. The edges (0,3) and (1,2) attain this bound. Both the matching and its certificate are required, including when a perfect matching exists.

## Interface

Implement the following public functions in `solution.zig` using Zig 0.17.1.

```zig
pub fn @"certify_matching"(@"n": i64, @"edges": []const i64) []const i64
```

Strings are UTF-8 byte slices. Lists and sets are slices. Set elements must be unique. Maps use UTF-8 string keys. Return an error from an error-union function when requested. Keep returned slices and map storage valid after the call. Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate_driver.zig) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from Sprint Bench original mathematics `sprint-math/matching-barrier` at `d192d6152f71` (AGPL-3.0-or-later, Sprint Bench contributors. Original problem, examples and checking code. Mathematical background: Jack Edmonds, Paths, Trees, and Flowers (1965), doi:10.4153/CJM-1965-045-4; Tutte–Berge matching min–max theorem.); see `NOTICE.md`.
