---
family: corpus
slot: codecontests-230-c-shifts-lobster
language: lobster2
corpus_language: lobster
revision: 2
base: ea6f242f8bb8e46f708d8cd7c4abc834478c78fc
base_files_sha256: 6a83ba640bb1907ec68a8fab161e6d6cdbdc8acf6feebc2e82c6d7d462e17040
cases_sha256: ca2cf981beb180241aa48490402e409a8aae15a044c3a23b6ffb66bad096d304
owned: main.lobster
licence: CC-BY-4.0
notice: extra/frontier/corpus/lobster2/codecontests-230-c-shifts-lobster.base/NOTICE.md
---
tier: pro
PATHS: main.lobster
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lobster2 source=codecontests/230-c-shifts kind=spec-impl

# Shifts (Lobster)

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

Write the whole Lobster program in `main.lobster`. Read the input from standard input. Print the answer to standard output. The judge compares whitespace-separated tokens. Use only the standard library. Edit only the file listed in PATHS.

The starter provides `read_input_line()`. Call it once for each row specified in Input. It joins the runtime’s 999-byte reads into a complete row and removes the line ending. A blank row and a read after EOF both return an empty string.

## Checking

Run `python3 tests/check.py` to check the published examples.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/230/C), via codeforces-or-description2code. See `NOTICE.md`.
