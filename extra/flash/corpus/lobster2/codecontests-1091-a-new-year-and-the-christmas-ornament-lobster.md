---
family: corpus
slot: codecontests-1091-a-new-year-and-the-christmas-ornament-lobster
language: lobster2
corpus_language: lobster
revision: 1
base: 010d6e06e3ea13993a312000292e7a383cb73f80
base_files_sha256: 8c8635e306f566596086de4150a469dc88d50beddc946c284f6b0b3b0f066771
cases_sha256: 1917a898b63c9f7ae5a9fefa78beddcd9025ddaa9ee4fdebd771417be59abef9
owned: main.lobster
licence: CC-BY-4.0
notice: extra/flash/corpus/lobster2/codecontests-1091-a-new-year-and-the-christmas-ornament-lobster.base/NOTICE.md
---
tier: flash
PATHS: main.lobster
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lobster2 source=codecontests/1091-a-new-year-and-the-christmas-ornament kind=spec-impl

# New Year and the Christmas Ornament (Lobster)

Alice and Bob are decorating a Christmas Tree. 

Alice wants only 3 types of ornaments to be used on the Christmas Tree: yellow, blue and red. They have y yellow ornaments, b blue ornaments and r red ornaments.

In Bob's opinion, a Christmas Tree will be beautiful if:

  * the number of blue ornaments used is greater by exactly 1 than the number of yellow ornaments, and 
  * the number of red ornaments used is greater by exactly 1 than the number of blue ornaments. 



That is, if they have 8 yellow ornaments, 13 blue ornaments and 9 red ornaments, we can choose 4 yellow, 5 blue and 6 red ornaments (5=4+1 and 6=5+1).

Alice wants to choose as many ornaments as possible, but she also wants the Christmas Tree to be beautiful according to Bob's opinion.

In the example two paragraphs above, we would choose 7 yellow, 8 blue and 9 red ornaments. If we do it, we will use 7+8+9=24 ornaments. That is the maximum number.

Since Alice and Bob are busy with preparing food to the New Year's Eve, they are asking you to find out the maximum number of ornaments that can be used in their beautiful Christmas Tree! 

It is guaranteed that it is possible to choose at least 6 (1+2+3=6) ornaments.

Input

The only line contains three integers y, b, r (1 ≤ y ≤ 100, 2 ≤ b ≤ 100, 3 ≤ r ≤ 100) — the number of yellow, blue and red ornaments. 

It is guaranteed that it is possible to choose at least 6 (1+2+3=6) ornaments.

Output

Print one number — the maximum number of ornaments that can be used. 

Examples

Input


8 13 9


Output


24

Input


13 3 6


Output


9

Note

In the first example, the answer is 7+8+9=24.

In the second example, the answer is 2+3+4=9.

## Interface

Write the whole program in `main.lobster` (Lobster v2026.8, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

Run `python3 tests/check.py`. Edit only `main.lobster`.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1091/A), via codeforces-or-description2code. See `NOTICE.md`.
