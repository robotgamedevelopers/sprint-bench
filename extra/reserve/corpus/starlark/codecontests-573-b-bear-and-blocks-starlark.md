---
family: corpus
slot: codecontests-573-b-bear-and-blocks-starlark
language: starlark
corpus_language: starlark
revision: 1
base: 8f1ef7f94c5b29ffd0fdaf36db7ed8df84d6bec6
base_files_sha256: 9aca373b0e1cfa7e65e0c54c267db7d964596c2dc8e7e9624ba5d4dc615d7a06
cases_sha256: efe829e8d8e57539fd41ae91d846b8cfc2651c9ef0bea86afe000c5a592f5ff5
owned: main.star
licence: CC-BY-4.0
notice: extra/reserve/corpus/starlark/codecontests-573-b-bear-and-blocks-starlark.base/NOTICE.md
---
tier: pro
PATHS: main.star
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=starlark source=codecontests/573-b-bear-and-blocks kind=spec-impl

# Bear and Blocks (Starlark)

## The task

Limak is a little bear who loves to play. Today he is playing by destroying block towers. He built n towers in a row. The i-th tower is made of hi identical blocks. For clarification see picture for the first sample.

Limak will repeat the following operation till everything is destroyed.

Block is called internal if it has all four neighbors, i.e. it has each side (top, left, down and right) adjacent to other block or to the floor. Otherwise, block is boundary. In one operation Limak destroys all boundary blocks. His paws are very fast and he destroys all those blocks at the same time.

Limak is ready to start. You task is to count how many operations will it take him to destroy all towers.

Input

The first line contains single integer n (1 ≤ n ≤ 10^5).

The second line contains n space-separated integers h1, h2, ..., hn (1 ≤ hi ≤ 10^9) — sizes of towers.

Output

Print the number of operations needed to destroy all towers.

Examples

Input

6
2 1 4 6 2 2


Output

3


Input

7
3 3 3 1 3 3 3


Output

2

Note

The picture below shows all three operations for the first sample test. Each time boundary blocks are marked with red color. 

<image> After first operation there are four blocks left and only one remains after second operation. This last block is destroyed in third operation.

## Interface

Write the whole program in `main.star` (Starlark (go.starlark.net, pinned), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) runs your program on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 573_B. Bear and Blocks` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/573/B), via codeforces-or-description2code.); see `NOTICE.md`.
