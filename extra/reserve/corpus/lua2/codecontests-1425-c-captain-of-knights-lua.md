---
family: corpus
slot: codecontests-1425-c-captain-of-knights-lua
language: lua2
corpus_language: lua
revision: 1
base: 044946cb75068cccdc506245265c4e809ae3ff5d
base_files_sha256: a408ed8fe9786d5696f5be5fb84a36f1d888ede0dc1f4e1fa9cfca5989a6e520
cases_sha256: d1ec39eb032ae5a08e0c7ff447c15e8c848f8da9dd4e3a81b59703982bce8739
owned: main.lua
licence: CC-BY-4.0
notice: extra/reserve/corpus/lua2/codecontests-1425-c-captain-of-knights-lua.base/NOTICE.md
---
tier: pro
PATHS: main.lua
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lua2 source=codecontests/1425-c-captain-of-knights kind=spec-impl

# Captain of Knights (Lua)

Mr. Chanek just won the national chess tournament and got a huge chessboard of size N × M. Bored with playing conventional chess, Mr. Chanek now defines a function F(X, Y), which denotes the minimum number of moves to move a knight from square (1, 1) to square (X, Y). It turns out finding F(X, Y) is too simple, so Mr. Chanek defines:

G(X, Y) = ∑_{i=X}^{N} ∑_{j=Y}^{M} F(i, j)

Given X and Y, you are tasked to find G(X, Y).

A knight can move from square (a, b) to square (a', b') if and only if |a - a'| > 0, |b - b'| > 0, and |a - a'| + |b - b'| = 3. Of course, the knight cannot leave the chessboard.

Input

The first line contains an integer T (1 ≤ T ≤ 100), the number of test cases.

Each test case contains a line with four integers X Y N M (3 ≤ X ≤ N ≤ 10^9, 3 ≤ Y ≤ M ≤ 10^9).

Output

For each test case, print a line with the value of G(X, Y) modulo 10^9 + 7.

Example

Input


2
3 4 5 6
5 5 8 8


Output


27
70

## Interface

Write the whole Lua program in `main.lua`. Read the input from standard input. Print the answer to standard output. The judge compares whitespace-separated tokens. Use only the standard library. Edit only the file listed in PATHS.

## Checking

Run `python3 tests/check.py` to check the published examples.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1425/C), via codeforces-or-description2code. See `NOTICE.md`.
