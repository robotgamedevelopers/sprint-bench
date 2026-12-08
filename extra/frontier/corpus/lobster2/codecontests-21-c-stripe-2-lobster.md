---
family: corpus
slot: codecontests-21-c-stripe-2-lobster
language: lobster2
corpus_language: lobster
revision: 2
base: c142aed7a14d740e75ad4b619008639c89299ba8
base_files_sha256: 709c61189f640d4d91deb3e12bf19cae7557fb330bc2e9344eac29fe871f1139
cases_sha256: 5128cd1ea0ada5f3a5d41275afac62a39a0dc37c9357af05dbcc18c2d295403d
owned: main.lobster
licence: CC-BY-4.0
notice: extra/frontier/corpus/lobster2/codecontests-21-c-stripe-2-lobster.base/NOTICE.md
---
tier: pro
PATHS: main.lobster
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lobster2 source=codecontests/21-c-stripe-2 kind=spec-impl

# Stripe 2 (Lobster)

Once Bob took a paper stripe of n squares (the height of the stripe is 1 square). In each square he wrote an integer number, possibly negative. He became interested in how many ways exist to cut this stripe into three pieces so that the sum of numbers from each piece is equal to the sum of numbers from any other piece, and each piece contains positive integer amount of squares. Would you help Bob solve this problem?

Input

The first input line contains integer n (1 ≤ n ≤ 10^5) — amount of squares in the stripe. The second line contains n space-separated numbers — they are the numbers written in the squares of the stripe. These numbers are integer and do not exceed 10000 in absolute value.

Output

Output the amount of ways to cut the stripe into three non-empty pieces so that the sum of numbers from each piece is equal to the sum of numbers from any other piece. Don't forget that it's allowed to cut the stripe along the squares' borders only.

Examples

Input

4
1 2 3 3


Output

1


Input

5
1 2 3 4 5


Output

0

## Interface

Write the whole Lobster program in `main.lobster`. Read the input from standard input. Print the answer to standard output. The judge compares whitespace-separated tokens. Use only the standard library. Edit only the file listed in PATHS.

The starter provides `read_input_line()`. Call it once for each row specified in Input. It joins the runtime’s 999-byte reads into a complete row and removes the line ending. A blank row and a read after EOF both return an empty string.

## Checking

Run `python3 tests/check.py` to check the published examples.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/21/C), via codeforces-or-description2code. See `NOTICE.md`.
