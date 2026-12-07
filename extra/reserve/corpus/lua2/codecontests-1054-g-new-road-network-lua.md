---
family: corpus
slot: codecontests-1054-g-new-road-network-lua
language: lua2
corpus_language: lua
revision: 1
base: 615d5e945b2c4e97006f3b075d0ee87b08683ddf
base_files_sha256: 6ca486c3ff64da2962deb24b22da806aefe107a11a253625500eff9ee0f82a40
cases_sha256: f45e87962d006cb5bb9bab7a4a50971bcbb48642f00025b73f29ffea62d33aba
owned: 1054_g_new_road_network.lua
licence: CC-BY-4.0
notice: extra/reserve/corpus/lua2/codecontests-1054-g-new-road-network-lua.base/NOTICE.md
---
tier: pro
PATHS: 1054_g_new_road_network.lua
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lua2 source=codecontests/1054-g-new-road-network kind=spec-impl

# New Road Network

Given a list of nonempty communities in a country, construct a connected road network with exactly n−1 undirected roads, such that every community induces a connected subtree. Citizens are numbered from 0 to n−1. Each of the m strings in communities has length n, uses only 0 and 1, and contains at least one 1. A 1 at index i means citizen i belongs to that community. Both n and m range from 1 through 2000 inclusive. Communities may repeat.

Return a list containing the two endpoints of each road consecutively, in any order or orientation. Any valid tree is accepted. If no such tree exists, return [-1]. For one citizen, a tree has zero roads, so return an empty list. Each call represents one test case.


## Interface

Return a module table in `1054_g_new_road_network.lua` with the following functions. Call each as a plain function, with positional arguments in the order shown.

- `road_network(communities: list<string>) -> list<int>` 

Use Lua 5.4 with 64-bit integers. Strings and map keys are UTF-8. Lists, tuples and sets are dense 1-based sequences; maps are string-keyed tables. An absent optional is nil at the call boundary. Inside a table, use `require("tests.fn_null")` as its absent-value sentinel. Return the value as a single result.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1054/G), via codeforces-or-description2code. See NOTICE.md.
