---
family: corpus
slot: sprint-math-matching-barrier-lua
language: lua2
corpus_language: lua
revision: 1
base: 66f4209c7dbd8f3e41f7f815f95c4d93f15c3935
base_files_sha256: ea89e0f8f35413ff8db7b2668acbcca51c9a19921d555373fb61a9f5d2fcea01
cases_sha256: 0f497dcc9fabae3273445b73388a3fa36d92758a819853756068a9e8284c7e0c
owned: matching_barrier.lua
licence: AGPL-3.0-or-later
notice: extra/reserve/corpus/lua2/sprint-math-matching-barrier-lua.base/NOTICE.md
---
tier: beyond
PATHS: matching_barrier.lua
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lua2 source=sprint-math/matching-barrier kind=spec-impl

# Maximum matching with a tight obstruction

Given a finite simple undirected graph, construct a largest possible matching and a set of vertices proving no larger matching exists.

Vertices are numbered from 0 through n−1, where 1 ≤ n ≤ 80. The second argument lists the endpoints of the edges in consecutive pairs. Edges have distinct endpoints. No unordered edge occurs twice. Isolated vertices and disconnected graphs are allowed.

Return exactly 2n integers. The first n describe a matching. Entry i is −1 if vertex i is unmatched, or the number of its mate. Each pair must be symmetric and must be an edge of the graph.

The remaining n entries describe a vertex set U. Entry n+i is 1 when i belongs to U and 0 otherwise. After removing U and its incident edges, let q be the number of connected components with an odd number of vertices. A valid submission must satisfy 2m = n + |U| − q, where m is the number of matched pairs. Return any matching and vertex set satisfying all of these conditions.

For example, a triangle with three additional vertices each adjacent only to vertex 0 admits at most two matched pairs. Taking U={0} leaves three isolated vertices and a component of size two, so n+|U|−q=4. The edges (0,3) and (1,2) attain this bound. Both the matching and its certificate are required, including when a perfect matching exists.


## Interface

Return a module table in `matching_barrier.lua` with the following functions. Call each as a plain function, with positional arguments in the order shown.

- `certify_matching(n: int, edges: list<int>) -> list<int>` 

Use Lua 5.4 with 64-bit integers. Strings and map keys are UTF-8. Lists, tuples and sets are dense 1-based sequences; maps are string-keyed tables. An absent optional is nil at the call boundary. Inside a table, use `require("tests.fn_null")` as its absent-value sentinel. Return the value as a single result.

## Checking

Run python3 tests/check.py. Edit only the file listed in PATHS.

## Source

Sprint Bench contributors. Original problem, examples and checking code. Mathematical background: Jack Edmonds, Paths, Trees, and Flowers (1965), doi:10.4153/CJM-1965-045-4; Tutte–Berge matching min–max theorem. See NOTICE.md for licence.
