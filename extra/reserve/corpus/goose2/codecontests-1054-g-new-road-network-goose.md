---
family: corpus
slot: codecontests-1054-g-new-road-network-goose
language: goose2
corpus_language: goose
revision: 1
base: e24f24a1a5b06280ce53ca2375c6a04ddbcf3187
base_files_sha256: 24fb2de120ad601f9fcec89211a661211e9642f141ef43f594f8f5227e5252b4
cases_sha256: 97320fe6783759471b3f59a2e560a099008e35cc3bbbf8218b83619fa7862539
owned: solution.goose
licence: CC-BY-4.0
notice: extra/reserve/corpus/goose2/codecontests-1054-g-new-road-network-goose.base/NOTICE.md
---
tier: pro
PATHS: solution.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=codecontests/1054-g-new-road-network kind=spec-impl

# New Road Network (Goose)

## The task

Given a list of nonempty communities in a country, construct a connected road network with exactly n−1 undirected roads, such that every community induces a connected subtree. Citizens are numbered from 0 to n−1. Each of the m strings in communities has length n, uses only 0 and 1, and contains at least one 1. A 1 at index i means citizen i belongs to that community. Both n and m range from 1 through 2000 inclusive. Communities may repeat.

Return a list containing the two endpoints of each road consecutively, in any order or orientation. Any valid tree is accepted. If no such tree exists, return [-1]. For one citizen, a tree has zero roads, so return an empty list. Each call represents one test case.

## Interface

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
fn solve_road_network(arg_communities: const u8[][]&) -> i64[]
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1054_G. New Road Network` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1054/G), via codeforces-or-description2code.); see `NOTICE.md`.
