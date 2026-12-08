---
family: corpus
slot: codecontests-1091-a-new-year-and-the-christmas-ornament-odin
language: odin
corpus_language: odin
revision: 1
base: dc6a9fced92a59b4bff4ef7a07f4f580063b911d
base_files_sha256: 613da4f364c83e1a203173fe67d3884c7e63fa2441741f82daa8756bc7477b5a
cases_sha256: 739d91d507c6d89a50700ff43628c11b89a48b5832ae0e4e4f91ecd6033e4dd5
owned: main/main.odin
licence: CC-BY-4.0
notice: extra/flash/corpus/odin/codecontests-1091-a-new-year-and-the-christmas-ornament-odin.base/NOTICE.md
---
tier: flash
PATHS: main/main.odin
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=odin source=codecontests/1091-a-new-year-and-the-christmas-ornament kind=spec-impl

# New Year and the Christmas Ornament (Odin)

## The task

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

Write the whole program in `main/main.odin` (Odin dev-2026-11a, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1091_A. New Year and the Christmas Ornament` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1091/A), via codeforces-or-description2code.); see `NOTICE.md`.
