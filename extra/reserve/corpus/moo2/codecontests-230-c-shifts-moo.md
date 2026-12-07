---
family: corpus
slot: codecontests-230-c-shifts-moo
language: moo2
corpus_language: moo
revision: 1
base: 6f2d869f7af0a5fb167bc46accbcbe098e5f020e
base_files_sha256: a1e479bb436b6baf7080fd48f3d89601a23289a5c5d6c40eebd06a119c4cf457
cases_sha256: 1307c0f35c56304b3beca041fac657cac6f0571246cb61ba626a3ceae8ca9b3b
owned: main.moo
licence: CC-BY-4.0
notice: extra/reserve/corpus/moo2/codecontests-230-c-shifts-moo.base/NOTICE.md
---
tier: pro
PATHS: main.moo
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=moo2 source=codecontests/230-c-shifts kind=spec-impl

# Shifts (Moo)

You are given a table consisting of n rows and m columns. Each cell of the table contains a number, 0 or 1. In one move we can choose some row of the table and cyclically shift its values either one cell to the left, or one cell to the right.

To cyclically shift a table row one cell to the right means to move the value of each cell, except for the last one, to the right neighboring cell, and to move the value of the last cell to the first cell. A cyclical shift of a row to the left is performed similarly, but in the other direction. For example, if we cyclically shift a row "00110" one cell to the right, we get a row "00011", but if we shift a row "00110" one cell to the left, we get a row "01100".

Determine the minimum number of moves needed to make some table column consist only of numbers 1.

Input

The first line contains two space-separated integers: n (1 ≤ n ≤ 100) — the number of rows in the table and m (1 ≤ m ≤ 10^4) — the number of columns in the table. Then n lines follow, each of them contains m characters "0" or "1": the j-th character of the i-th line describes the contents of the cell in the i-th row and in the j-th column of the table.

It is guaranteed that the description of the table contains no other characters besides "0" and "1".

Output

Print a single number: the minimum number of moves needed to get only numbers 1 in some column of the table. If this is impossible, print -1.

Examples

Input

3 6
101010
000100
100000


Output

3


Input

2 3
111
000


Output

-1

Note

In the first sample one way to achieve the goal with the least number of moves is as follows: cyclically shift the second row to the right once, then shift the third row to the left twice. Then the table column before the last one will contain only 1s.

In the second sample one can't shift the rows to get a column containing only 1s.

## Interface

Write the whole Moo program in `main.moo`. It receives the complete input as one program vararg containing lower-case hexadecimal bytes. Print the answer to standard output. The judge compares whitespace-separated tokens. Use only the standard library. Edit only the file listed in PATHS.

## Checking

Run `python3 tests/check.py` to check the published examples.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/230/C), via codeforces-or-description2code. See `NOTICE.md`.
