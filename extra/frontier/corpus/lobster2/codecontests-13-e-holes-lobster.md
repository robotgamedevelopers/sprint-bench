---
family: corpus
slot: codecontests-13-e-holes-lobster
language: lobster2
corpus_language: lobster
revision: 2
base: c612b764693a30bf94a47320eda3be399e60c67e
base_files_sha256: 4b3fe3ab975f4ec3684875c4f1bcc9aeef88171000d4d7611f526893ce7f2135
cases_sha256: ad1ec0976ea1e86f421d2767ac93d3e84f7a35701419508770c5b6d4714414ca
owned: main.lobster
licence: CC-BY-4.0
notice: extra/frontier/corpus/lobster2/codecontests-13-e-holes-lobster.base/NOTICE.md
---
tier: frontier
PATHS: main.lobster
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lobster2 source=codecontests/13-e-holes kind=spec-impl

# Holes (Lobster)

Little Petya likes to play a lot. Most of all he likes to play a game «Holes». This is a game for one person with following rules:

There are N holes located in a single row and numbered from left to right with numbers from 1 to N. Each hole has it's own power (hole number i has the power ai). If you throw a ball into hole i it will immediately jump to hole i + ai, then it will jump out of it and so on. If there is no hole with such number, the ball will just jump out of the row. On each of the M moves the player can perform one of two actions: 

  * Set the power of the hole a to value b. 
  * Throw a ball into the hole a and count the number of jumps of a ball before it jump out of the row and also write down the number of the hole from which it jumped out just before leaving the row. 



Petya is not good at math, so, as you have already guessed, you are to perform all computations.

Input

The first line contains two integers N and M (1 ≤ N ≤ 10^5, 1 ≤ M ≤ 10^5) — the number of holes in a row and the number of moves. The second line contains N positive integers not exceeding N — initial values of holes power. The following M lines describe moves made by Petya. Each of these line can be one of the two types: 

  * 0 a b
  * 1 a

Type 0 means that it is required to set the power of hole a to b, and type 1 means that it is required to throw a ball into the a-th hole. Numbers a and b are positive integers do not exceeding N.

Output

For each move of the type 1 output two space-separated numbers on a separate line — the number of the last hole the ball visited before leaving the row and the number of jumps it made.

Examples

Input

8 5
1 1 1 1 1 2 8 2
1 1
0 1 3
1 1
0 3 4
1 2


Output

8 7
8 5
7 3

## Interface

Write the whole Lobster program in `main.lobster`. Read the input from standard input. Print the answer to standard output. The judge compares whitespace-separated tokens. Use only the standard library. Edit only the file listed in PATHS.

The starter provides `read_input_line()`. Call it once for each row specified in Input. It joins the runtime’s 999-byte reads into a complete row and removes the line ending. A blank row and a read after EOF both return an empty string. Print each answer row separately, or increase `set_print_length` before printing a single string longer than 100,000 bytes.

## Checking

Run `python3 tests/check.py` to check the published examples.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/13/E), via codeforces-or-description2code. See `NOTICE.md`.
