---
family: corpus
slot: codecontests-476-a-dreamoon-and-stairs-moo
language: moo2
corpus_language: moo
revision: 1
base: 83f6eb71880e4a2fe36fe622c236d0b225ebfb82
base_files_sha256: 763827e9d792ee62018bf820dd9ee5f4e8dda870b3092f4d384d168544cdd331
cases_sha256: 2867fc96dba7372419abeff378f69c8bd0120d2b5dcd331fc91018c2710b51a6
owned: main.moo
licence: CC-BY-4.0
notice: extra/flash/corpus/moo2/codecontests-476-a-dreamoon-and-stairs-moo.base/NOTICE.md
---
tier: pro
PATHS: main.moo
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=moo2 source=codecontests/476-a-dreamoon-and-stairs kind=spec-impl

# Dreamoon and Stairs (Moo)

Dreamoon wants to climb up a stair of n steps. He can climb 1 or 2 steps at each move. Dreamoon wants the number of moves to be a multiple of an integer m. 

What is the minimal number of moves making him climb to the top of the stairs that satisfies his condition?

Input

The single line contains two space separated integers n, m (0 < n ≤ 10000, 1 < m ≤ 10).

Output

Print a single integer — the minimal number of moves being a multiple of m. If there is no way he can climb satisfying condition print  - 1 instead.

Examples

Input

10 2


Output

6


Input

3 5


Output

-1

Note

For the first sample, Dreamoon could climb in 6 moves with following sequence of steps: {2, 2, 2, 2, 1, 1}.

For the second sample, there are only three valid sequence of steps {2, 1}, {1, 2}, {1, 1, 1} with 2, 2, and 3 steps respectively. All these numbers are not multiples of 5.

## Interface

Write the whole program in `main.moo` (Moo 1.3, standard library only). It receives the input bytes in lower-case hexadecimal as its first program vararg. Write the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

Run `python3 tests/check.py`. Edit only `main.moo`.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/476/A), via codeforces-or-description2code. See `NOTICE.md`.
