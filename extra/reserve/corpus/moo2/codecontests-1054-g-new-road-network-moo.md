---
family: corpus
slot: codecontests-1054-g-new-road-network-moo
language: moo2
corpus_language: moo
revision: 1
base: be24c3ba63b28cb1dac3771907a7b4134a65caf0
base_files_sha256: 42166deaff7d5355d5eb11efff67969b2b764f4530d3143be977c83c2fd253f1
cases_sha256: db10dd2ea0335f5c0c53102a84a9108a928ac02679b8ce7e44b8fde4c84a278f
owned: solution.moo
licence: CC-BY-4.0
notice: extra/reserve/corpus/moo2/codecontests-1054-g-new-road-network-moo.base/NOTICE.md
---
tier: pro
PATHS: solution.moo
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=moo2 source=codecontests/1054-g-new-road-network kind=spec-impl

# New Road Network

Given a list of nonempty communities in a country, construct a connected road network with exactly n−1 undirected roads, such that every community induces a connected subtree. Citizens are numbered from 0 to n−1. Each of the m strings in communities has length n, uses only 0 and 1, and contains at least one 1. A 1 at index i means citizen i belongs to that community. Both n and m range from 1 through 2000 inclusive. Communities may repeat.

Return a list containing the two endpoints of each road consecutively, in any order or orientation. Any valid tree is accepted. If no such tree exists, return [-1]. For one citizen, a tree has zero roads, so return an empty list. Each call represents one test case.


## Interface

Implement the following functions in the table returned by `solution.moo` (Moo 1.3).

```luau
type Integer = number | string
solution["road_network"] = function(arg_communities: {string}): {Integer}
```

Use a native integral number for magnitudes up to 140737488355327 and a canonical decimal string for larger signed 64-bit magnitudes. Strings are UTF-8 byte strings. Lists and sets are dense one-based arrays; set elements must be unique. Maps use string keys. A tuple uses fields v1, v2, and so on. An optional is {} for absent or {value=x} for present.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1054/G), via codeforces-or-description2code. See NOTICE.md.
