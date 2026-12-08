---
family: corpus
slot: codecontests-1047-b-cover-points-lua
language: lua2
corpus_language: lua
revision: 1
base: 20c461631e384808f08d763b88c1baf87a5ba126
base_files_sha256: 65c99374160ec206d46e21bf3986af0d74904f4434b5c7dcd8c35ab05baca48e
cases_sha256: cf75f2f5573c27cc3b4d9bdb2ad0074906306e2fe35785b4fc6a58b3ac2a91b6
owned: main.lua
licence: CC-BY-4.0
notice: extra/flash/corpus/lua2/codecontests-1047-b-cover-points-lua.base/NOTICE.md
---
tier: flash
PATHS: main.lua
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lua2 source=codecontests/1047-b-cover-points kind=spec-impl

# Cover Points (Lua)

There are n points on the plane, (x_1,y_1), (x_2,y_2), …, (x_n,y_n).

You need to place an isosceles triangle with two sides on the coordinate axis to cover all points (a point is covered if it lies inside the triangle or on the side of the triangle). Calculate the minimum length of the shorter side of the triangle.

Input

First line contains one integer n (1 ≤ n ≤ 10^5).

Each of the next n lines contains two integers x_i and y_i (1 ≤ x_i,y_i ≤ 10^9).

Output

Print the minimum length of the shorter side of the triangle. It can be proved that it's always an integer.

Examples

Input

3
1 1
1 2
2 1


Output

3

Input

4
1 1
1 2
2 1
2 2


Output

4

Note

Illustration for the first example: <image>

Illustration for the second example: <image>

## Interface

Write the whole program in `main.lua` (Lua 5.4, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

Run `python3 tests/check.py`. Edit only `main.lua`.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1047/B), via codeforces-or-description2code. See `NOTICE.md`.
