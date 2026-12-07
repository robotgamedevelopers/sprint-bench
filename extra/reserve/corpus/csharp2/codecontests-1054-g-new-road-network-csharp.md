---
family: corpus
slot: codecontests-1054-g-new-road-network-csharp
language: csharp2
corpus_language: csharp
revision: 1
base: 8fb2470e1cf55688b52dc013033585844c8c0001
base_files_sha256: c1d7749ec237fbc688177791fbfed2241ce2711a95deac3d6b8c444a0fa379cb
cases_sha256: b0cfd89be9cedfbe3021bcdf75b4673171988936b0b423092ee523835e6f5fc8
owned: Solution.cs
licence: CC-BY-4.0
notice: extra/reserve/corpus/csharp2/codecontests-1054-g-new-road-network-csharp.base/NOTICE.md
---
tier: pro
PATHS: Solution.cs
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=csharp2 source=codecontests/1054-g-new-road-network kind=spec-impl

# New Road Network

Given a list of nonempty communities in a country, construct a connected road network with exactly n−1 undirected roads, such that every community induces a connected subtree. Citizens are numbered from 0 to n−1. Each of the m strings in communities has length n, uses only 0 and 1, and contains at least one 1. A 1 at index i means citizen i belongs to that community. Both n and m range from 1 through 2000 inclusive. Communities may repeat.

Return a list containing the two endpoints of each road consecutively, in any order or orientation. Any valid tree is accepted. If no such tree exists, return [-1]. For one citizen, a tree has zero roads, so return an empty list. Each call represents one test case.


## Interface

Implement these static methods in class `Solution`, in `Solution.cs` (.NET 10, standard library).

```csharp
public static long[] @road_network(string[] @communities)
```

Lists and sets use arrays. Return each set member once. Maps use ordinal string keys. Integers are signed 64-bit values. The @ prefix escapes C# identifiers.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1054/G), via codeforces-or-description2code. See NOTICE.md.
