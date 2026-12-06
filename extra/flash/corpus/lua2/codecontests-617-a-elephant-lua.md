---
family: corpus
slot: codecontests-617-a-elephant-lua
language: lua2
corpus_language: lua
revision: 1
base: 0326fa0b2fe9ba91b5b65266c696a373756e84fa
base_files_sha256: a6fbb0f41297583bca0331ac77520551458ee3e7999bffb027976ca32653d2d6
cases_sha256: b11c5454688449b50821757b48c84b8d23e81a42cf2d8d8358ba0da88182d8b4
owned: main.lua
licence: CC-BY-4.0
notice: extra/flash/corpus/lua2/codecontests-617-a-elephant-lua.base/NOTICE.md
---
tier: flash
PATHS: main.lua
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lua2 source=codecontests/617-a-elephant kind=spec-impl

# Elephant (Lua)

An elephant decided to visit his friend. It turned out that the elephant's house is located at point 0 and his friend's house is located at point x(x > 0) of the coordinate line. In one step the elephant can move 1, 2, 3, 4 or 5 positions forward. Determine, what is the minimum number of steps he need to make in order to get to his friend's house.

Input

The first line of the input contains an integer x (1 ≤ x ≤ 1 000 000) — The coordinate of the friend's house.

Output

Print the minimum number of steps that elephant needs to make to get from point 0 to point x.

Examples

Input

5


Output

1


Input

12


Output

3

Note

In the first sample the elephant needs to make one step of length 5 to reach the point x.

In the second sample the elephant can get to point x if he moves by 3, 5 and 4. There are other ways to get the optimal answer but the elephant cannot reach x in less than three moves.

## Interface

Write the whole program in `main.lua` (Lua 5.4, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

Run `python3 tests/check.py`. Edit only `main.lua`.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/617/A), via codeforces-or-description2code. See `NOTICE.md`.
