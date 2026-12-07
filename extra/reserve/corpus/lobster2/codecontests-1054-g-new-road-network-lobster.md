---
family: corpus
slot: codecontests-1054-g-new-road-network-lobster
language: lobster2
corpus_language: lobster
revision: 1
base: 1842afb8ca5e00f8b3cec14513c3d004d000da93
base_files_sha256: 4f6dcf32c989d814763e7304fe3c2cea79639523e86c2416c1e1b623f6232bd4
cases_sha256: 2f13896703cd4ef3dbe3ff5f20cf7bce7e671dc520f022f1acbe34d96126a698
owned: solution.lobster
licence: CC-BY-4.0
notice: extra/reserve/corpus/lobster2/codecontests-1054-g-new-road-network-lobster.base/NOTICE.md
---
tier: pro
PATHS: solution.lobster
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lobster2 source=codecontests/1054-g-new-road-network kind=spec-impl

# New Road Network

Given a list of nonempty communities in a country, construct a connected road network with exactly n−1 undirected roads, such that every community induces a connected subtree. Citizens are numbered from 0 to n−1. Each of the m strings in communities has length n, uses only 0 and 1, and contains at least one 1. A 1 at index i means citizen i belongs to that community. Both n and m range from 1 through 2000 inclusive. Communities may repeat.

Return a list containing the two endpoints of each road consecutively, in any order or orientation. Any valid tree is accepted. If no such tree exists, return [-1]. For one citizen, a tree has zero roads, so return an empty list. Each call represents one test case.


## Interface

Implement the following functions in `solution.lobster` using Lobster v2026.8 (compiler acc66d71). Import `card_types.lobster` for the supplied types.

```lobster
def solve_road_network(arg_communities: [string]) -> [int]
```

Integers are signed 64-bit, floats are binary64 and strings are UTF-8. Lists and sets use vectors. An optional is a vector containing zero or one element. Maps use the standard string-keyed dictionary. Tuple classes in `card_types.lobster` have fields item0, item1 and so on. A two-result function returns a success flag and its value. On a specified domain error, return false with a correctly typed placeholder. Print nothing.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1054/G), via codeforces-or-description2code. See NOTICE.md.
