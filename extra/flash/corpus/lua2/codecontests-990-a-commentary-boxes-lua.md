---
family: corpus
slot: codecontests-990-a-commentary-boxes-lua
language: lua2
corpus_language: lua
revision: 1
base: 99e26046e1f55e1df45568f04b7ef827ed1f0d3a
base_files_sha256: 76ab6c557c4a0ad03f4b5e3ec6a960acaefedf31161e00681c1c3b3f3e3f60ce
cases_sha256: 7b890d89a7c7d5ab791eb457fd99cf7b538fc35ba9d186b852c0554e46b0f026
owned: main.lua
licence: CC-BY-4.0
notice: extra/flash/corpus/lua2/codecontests-990-a-commentary-boxes-lua.base/NOTICE.md
---
tier: flash
PATHS: main.lua
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lua2 source=codecontests/990-a-commentary-boxes kind=spec-impl

# Commentary Boxes (Lua)

Berland Football Cup starts really soon! Commentators from all over the world come to the event.

Organizers have already built n commentary boxes. m regional delegations will come to the Cup. Every delegation should get the same number of the commentary boxes. If any box is left unoccupied then the delegations will be upset. So each box should be occupied by exactly one delegation.

If n is not divisible by m, it is impossible to distribute the boxes to the delegations at the moment.

Organizers can build a new commentary box paying a burles and demolish a commentary box paying b burles. They can both build and demolish boxes arbitrary number of times (each time paying a corresponding fee). It is allowed to demolish all the existing boxes.

What is the minimal amount of burles organizers should pay to satisfy all the delegations (i.e. to make the number of the boxes be divisible by m)?

Input

The only line contains four integer numbers n, m, a and b (1 ≤ n, m ≤ 10^{12}, 1 ≤ a, b ≤ 100), where n is the initial number of the commentary boxes, m is the number of delegations to come, a is the fee to build a box and b is the fee to demolish a box.

Output

Output the minimal amount of burles organizers should pay to satisfy all the delegations (i.e. to make the number of the boxes be divisible by m). It is allowed that the final number of the boxes is equal to 0.

Examples

Input

9 7 3 8


Output

15


Input

2 7 3 7


Output

14


Input

30 6 17 19


Output

0

Note

In the first example organizers can build 5 boxes to make the total of 14 paying 3 burles for the each of them.

In the second example organizers can demolish 2 boxes to make the total of 0 paying 7 burles for the each of them.

In the third example organizers are already able to distribute all the boxes equally among the delegations, each one get 5 boxes.

## Interface

Write the whole program in `main.lua` (Lua 5.4, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

Run `python3 tests/check.py`. Edit only `main.lua`.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/990/A), via codeforces-or-description2code. See `NOTICE.md`.
