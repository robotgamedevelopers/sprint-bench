---
family: corpus
slot: codecontests-1054-g-new-road-network-odin
language: odin
corpus_language: odin
revision: 1
base: 12a048bb8eb95d3a40f7c9adcc5fe8df86608bba
base_files_sha256: 1dfcf12407ee7734ee47757651ba6a6ffbd11586b23ab9639efa994644d13998
cases_sha256: 33a170a3da78125cfc7b35e9c6db6670a95514bac77c6c56582f4d8b2666a62d
owned: solution/solution.odin
licence: CC-BY-4.0
notice: extra/reserve/corpus/odin/codecontests-1054-g-new-road-network-odin.base/NOTICE.md
---
tier: pro
PATHS: solution/solution.odin
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=odin source=codecontests/1054-g-new-road-network kind=spec-impl

# New Road Network

Given a list of nonempty communities in a country, construct a connected road network with exactly n−1 undirected roads, such that every community induces a connected subtree. Citizens are numbered from 0 to n−1. Each of the m strings in communities has length n, uses only 0 and 1, and contains at least one 1. A 1 at index i means citizen i belongs to that community. Both n and m range from 1 through 2000 inclusive. Communities may repeat.

Return a list containing the two endpoints of each road consecutively, in any order or orientation. Any valid tree is accepted. If no such tree exists, return [-1]. For one citizen, a tree has zero roads, so return an empty list. Each call represents one test case.


## Interface

Implement these procedures in `solution/solution.odin`, package `solution`,
using Odin dev-2026-11 or newer and its standard library.

```odin
road_network :: proc(communities: []string) -> []i64
// Input strings for this procedure are ASCII.
```

Integers are signed 64-bit. Lists and sets use slices. Set members must be unique. optional values use the built-in Maybe(T) union (nil means absent).
Do not print to standard output.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1054/G), via codeforces-or-description2code. See NOTICE.md.
