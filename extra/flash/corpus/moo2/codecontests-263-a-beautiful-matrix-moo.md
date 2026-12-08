---
family: corpus
slot: codecontests-263-a-beautiful-matrix-moo
language: moo2
corpus_language: moo
revision: 1
base: 3c307b141f8e7ce80179a76f147e88e311fc5007
base_files_sha256: c703022266738739fb32ea50264f19039a2fafa5f3521aebdf09debdc2f00ef3
cases_sha256: 3bef3d1d9c5a6ca4558dbf44ff518023435d1ef10f94cee4a29d6289fe094f33
owned: main.moo
licence: CC-BY-4.0
notice: extra/flash/corpus/moo2/codecontests-263-a-beautiful-matrix-moo.base/NOTICE.md
---
tier: pro
PATHS: main.moo
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=moo2 source=codecontests/263-a-beautiful-matrix kind=spec-impl

# Beautiful Matrix (Moo)

You've got a 5 × 5 matrix, consisting of 24 zeroes and a single number one. Let's index the matrix rows by numbers from 1 to 5 from top to bottom, let's index the matrix columns by numbers from 1 to 5 from left to right. In one move, you are allowed to apply one of the two following transformations to the matrix:

  1. Swap two neighboring matrix rows, that is, rows with indexes i and i + 1 for some integer i (1 ≤ i < 5). 
  2. Swap two neighboring matrix columns, that is, columns with indexes j and j + 1 for some integer j (1 ≤ j < 5). 



You think that a matrix looks beautiful, if the single number one of the matrix is located in its middle (in the cell that is on the intersection of the third row and the third column). Count the minimum number of moves needed to make the matrix beautiful.

Input

The input consists of five lines, each line contains five integers: the j-th integer in the i-th line of the input represents the element of the matrix that is located on the intersection of the i-th row and the j-th column. It is guaranteed that the matrix consists of 24 zeroes and a single number one.

Output

Print a single integer — the minimum number of moves needed to make the matrix beautiful.

Examples

Input

0 0 0 0 0
0 0 0 0 1
0 0 0 0 0
0 0 0 0 0
0 0 0 0 0


Output

3


Input

0 0 0 0 0
0 0 0 0 0
0 1 0 0 0
0 0 0 0 0
0 0 0 0 0


Output

1

## Interface

Write the whole program in `main.moo` (Moo 1.3, standard library only). It receives the input bytes in lower-case hexadecimal as its first program vararg. Write the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

Run `python3 tests/check.py`. Edit only `main.moo`.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/263/A), via codeforces-or-description2code. See `NOTICE.md`.
