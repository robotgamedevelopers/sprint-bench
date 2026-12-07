---
family: corpus
slot: sprint-math-matching-barrier-lobster
language: lobster2
corpus_language: lobster
revision: 1
base: b5deb7773c9dfe2bb5996b41a6636afd1f22d65d
base_files_sha256: b3c855434bf57ca43d09c2ee619416abfaa7b80dd6aa35ab0181dd9110c406db
cases_sha256: 686114c699ba36697f2b9b98143f248b4e87313164f7191a32b61412ad8deea8
owned: solution.lobster
licence: AGPL-3.0-or-later
notice: extra/reserve/corpus/lobster2/sprint-math-matching-barrier-lobster.base/NOTICE.md
---
tier: beyond
PATHS: solution.lobster
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lobster2 source=sprint-math/matching-barrier kind=spec-impl

# Maximum matching with a tight obstruction

Given a finite simple undirected graph, construct a largest possible matching and a set of vertices proving no larger matching exists.

Vertices are numbered from 0 through n−1, where 1 ≤ n ≤ 80. The second argument lists the endpoints of the edges in consecutive pairs. Edges have distinct endpoints. No unordered edge occurs twice. Isolated vertices and disconnected graphs are allowed.

Return exactly 2n integers. The first n describe a matching. Entry i is −1 if vertex i is unmatched, or the number of its mate. Each pair must be symmetric and must be an edge of the graph.

The remaining n entries describe a vertex set U. Entry n+i is 1 when i belongs to U and 0 otherwise. After removing U and its incident edges, let q be the number of connected components with an odd number of vertices. A valid submission must satisfy 2m = n + |U| − q, where m is the number of matched pairs. Return any matching and vertex set satisfying all of these conditions.

For example, a triangle with three additional vertices each adjacent only to vertex 0 admits at most two matched pairs. Taking U={0} leaves three isolated vertices and a component of size two, so n+|U|−q=4. The edges (0,3) and (1,2) attain this bound. Both the matching and its certificate are required, including when a perfect matching exists.


## Interface

Implement the following functions in `solution.lobster` using Lobster v2026.8 (compiler acc66d71). Import `card_types.lobster` for the supplied types.

```lobster
def solve_certify_matching(arg_n: int, arg_edges: [int]) -> [int]
```

Integers are signed 64-bit, floats are binary64 and strings are UTF-8. Lists and sets use vectors. An optional is a vector containing zero or one element. Maps use the standard string-keyed dictionary. Tuple classes in `card_types.lobster` have fields item0, item1 and so on. A two-result function returns a success flag and its value. On a specified domain error, return false with a correctly typed placeholder. Print nothing.

## Checking

Run python3 tests/check.py. Edit only the file listed in PATHS.

## Source

Sprint Bench contributors. Original problem, examples and checking code. Mathematical background: Jack Edmonds, Paths, Trees, and Flowers (1965), doi:10.4153/CJM-1965-045-4; Tutte–Berge matching min–max theorem. See NOTICE.md for licence.
