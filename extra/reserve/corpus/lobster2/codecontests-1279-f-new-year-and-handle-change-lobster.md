---
family: corpus
slot: codecontests-1279-f-new-year-and-handle-change-lobster
language: lobster2
corpus_language: lobster
revision: 1
base: 4514441ac3ecf534c3d3dbd8b55fbd726bf080b1
base_files_sha256: 99bf3cd78cfba7c73f668103bf506e5ad6e08f82f6daed65612ca72c84d8bf07
cases_sha256: 5c0b9a7536ba6c88d1cf7dbdc6033e0439d335fe55a3a53c601d1e7736de8ee3
owned: main.lobster
licence: CC-BY-4.0
notice: extra/reserve/corpus/lobster2/codecontests-1279-f-new-year-and-handle-change-lobster.base/NOTICE.md
---
tier: pro
PATHS: main.lobster
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lobster2 source=codecontests/1279-f-new-year-and-handle-change kind=spec-impl

# New Year and Handle Change (Lobster)

New Year is getting near. So it's time to change handles on codeforces. Mishka wants to change his handle but in such a way that people would not forget who he is.

To make it work, he only allowed to change letters case. More formally, during one handle change he can choose any segment of his handle [i; i + l - 1] and apply tolower or toupper to all letters of his handle on this segment (more fomally, replace all uppercase letters with corresponding lowercase or vice versa). The length l is fixed for all changes.

Because it is not allowed to change codeforces handle too often, Mishka can perform at most k such operations. What is the minimum value of min(lower, upper) (where lower is the number of lowercase letters, and upper is the number of uppercase letters) can be obtained after optimal sequence of changes?

Input

The first line of the input contains three integers n, k and l (1 ≤ n, k, l ≤ 10^6, l ≤ n) — the length of Mishka's handle, the number of changes and the length of the segment.

The second line of the input contains one string s, consisting of n lowercase and uppercase Latin letters — Mishka's handle.

Output

Print one integer — the minimum value of min(lower, upper) after that Mishka change his handle at most k times in a way described in the problem statement.

Examples

Input


7 1 4
PikMike


Output


0


Input


15 2 2
AaAaAAaaAAAAaaA


Output


2


Input


14 2 6
aBcdEFGHIJklMn


Output


0


Input


9 2 2
aAaAAAaaA


Output


1

## Interface

Write the whole Lobster program in `main.lobster`. Read the input from standard input. Print the answer to standard output. The judge compares whitespace-separated tokens. Use only the standard library. Edit only the file listed in PATHS.

## Checking

Run `python3 tests/check.py` to check the published examples.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1279/F), via codeforces-or-description2code. See `NOTICE.md`.
