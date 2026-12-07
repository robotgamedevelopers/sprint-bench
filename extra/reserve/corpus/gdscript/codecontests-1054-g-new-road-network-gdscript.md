---
family: corpus
slot: codecontests-1054-g-new-road-network-gdscript
language: gdscript
corpus_language: gdscript
revision: 1
base: 086966e8453bc4cb14dd42820ff561fb88291482
base_files_sha256: 5ec11b0108ef204c5773bb7b4da67b9dd323f1aeb0186ea082711ea4b7059a06
cases_sha256: b24d3bd92203e37bce256900f7e41f027caf862cf945cd71405030a60583b8c6
owned: solution.gd
licence: CC-BY-4.0
notice: extra/reserve/corpus/gdscript/codecontests-1054-g-new-road-network-gdscript.base/NOTICE.md
---
tier: pro
PATHS: solution.gd
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=gdscript source=codecontests/1054-g-new-road-network kind=spec-impl

# New Road Network (GDScript)

## The task

Given a list of nonempty communities in a country, construct a connected road network with exactly n−1 undirected roads, such that every community induces a connected subtree. Citizens are numbered from 0 to n−1. Each of the m strings in communities has length n, uses only 0 and 1, and contains at least one 1. A 1 at index i means citizen i belongs to that community. Both n and m range from 1 through 2000 inclusive. Communities may repeat.

Return a list containing the two endpoints of each road consecutively, in any order or orientation. Any valid tree is accepted. If no such tree exists, return [-1]. For one citizen, a tree has zero roads, so return an empty list. Each call represents one test case.

## Interface

Implement the static methods in `solution.gd` using Godot 4.7.2 and its standard library.

```gdscript
static func solve_road_network(arg_communities: Array) -> Array:
```

- `solve_road_network` returns `list<int>`. 

Use signed 64-bit `int`, double-precision `float`, Unicode `String`, and `bool`. Lists, tuples and sets use Array, maps use Dictionary with String keys, and optional values use null for absence. Functions that can signal an error return a Variant holding the normal result or the StringName `&"card_error"`.


## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.gd) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1054_G. New Road Network` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1054/G), via codeforces-or-description2code.); see `NOTICE.md`.
