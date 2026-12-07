---
family: corpus
slot: codecontests-235-c-cyclical-quest-lobster
language: lobster2
corpus_language: lobster
revision: 1
base: c37936c4d6c2689fd2f26248fb0dd0ce8a337641
base_files_sha256: e31b304a0916f10eb4ad2b3f6595130043551a95ac3d6a3dde0981b946bf8200
cases_sha256: 43457b9eb75497fd03bd2954f08c428d777092c47e5cc0a2480790eaab8e1119
owned: main.lobster
licence: CC-BY-4.0
notice: extra/reserve/corpus/lobster2/codecontests-235-c-cyclical-quest-lobster.base/NOTICE.md
---
tier: frontier
PATHS: main.lobster
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lobster2 source=codecontests/235-c-cyclical-quest kind=spec-impl

# Cyclical Quest (Lobster)

Some days ago, WJMZBMR learned how to answer the query "how many times does a string x occur in a string s" quickly by preprocessing the string s. But now he wants to make it harder.

So he wants to ask "how many consecutive substrings of s are cyclical isomorphic to a given string x". You are given string s and n strings xi, for each string xi find, how many consecutive substrings of s are cyclical isomorphic to xi.

Two strings are called cyclical isomorphic if one can rotate one string to get the other one. 'Rotate' here means 'to take some consecutive chars (maybe none) from the beginning of a string and put them back at the end of the string in the same order'. For example, string "abcde" can be rotated to string "deabc". We can take characters "abc" from the beginning and put them at the end of "de".

Input

The first line contains a non-empty string s. The length of string s is not greater than 10^6 characters.

The second line contains an integer n (1 ≤ n ≤ 10^5) — the number of queries. Then n lines follow: the i-th line contains the string xi — the string for the i-th query. The total length of xi is less than or equal to 10^6 characters.

In this problem, strings only consist of lowercase English letters.

Output

For each query xi print a single integer that shows how many consecutive substrings of s are cyclical isomorphic to xi. Print the answers to the queries in the order they are given in the input.

Examples

Input

baabaabaaa
5
a
ba
baa
aabaa
aaba


Output

7
5
7
3
5


Input

aabbaa
3
aa
aabb
abba


Output

2
3
3

## Interface

Write the whole Lobster program in `main.lobster`. Read the input from standard input. Print the answer to standard output. The judge compares whitespace-separated tokens. Use only the standard library. Edit only the file listed in PATHS.

## Checking

Run `python3 tests/check.py` to check the published examples.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/235/C), via codeforces-or-description2code. See `NOTICE.md`.
