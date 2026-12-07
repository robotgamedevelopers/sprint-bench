---
family: corpus
slot: codecontests-1586-i-omkar-and-mosaic-scala
language: scala
corpus_language: scala
revision: 1
base: faed656770da92ac54e811cf055f10f08eb2ecf0
base_files_sha256: 632ae8139c67f32629e7100b02a49516b7539c67cc03a98d0c5a0678bf52e19f
cases_sha256: f606498c2e507fa8e605278cf3c06ee51988b26b3f13c531f64b20e39d8316b4
owned: main.scala
licence: CC-BY-4.0
notice: extra/reserve/corpus/scala/codecontests-1586-i-omkar-and-mosaic-scala.base/NOTICE.md
---
tier: pro
PATHS: main.scala
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=scala source=codecontests/1586-i-omkar-and-mosaic kind=spec-impl

# Omkar and Mosaic (Scala)

## The task

Omkar is creating a mosaic using colored square tiles, which he places in an n × n grid. When the mosaic is complete, each cell in the grid will have either a glaucous or sinoper tile. However, currently he has only placed tiles in some cells. 

A completed mosaic will be a mastapeece if and only if each tile is adjacent to exactly 2 tiles of the same color (2 tiles are adjacent if they share a side.) Omkar wants to fill the rest of the tiles so that the mosaic becomes a mastapeece. Now he is wondering, is the way to do this unique, and if it is, what is it?

Input

The first line contains a single integer n (1 ≤ n ≤ 2000).

Then follow n lines with n characters in each line. The i-th character in the j-th line corresponds to the cell in row i and column j of the grid, and will be S if Omkar has placed a sinoper tile in this cell, G if Omkar has placed a glaucous tile, . if it's empty. 

Output

On the first line, print UNIQUE if there is a unique way to get a mastapeece, NONE if Omkar cannot create any, and MULTIPLE if there is more than one way to do so. All letters must be uppercase.

If you print UNIQUE, then print n additional lines with n characters in each line, such that the i-th character in the j^{th} line is S if the tile in row i and column j of the mastapeece is sinoper, and G if it is glaucous. 

Examples

Input


4
S...
..G.
....
...S


Output


MULTIPLE


Input


6
S.....
....G.
..S...
.....S
....G.
G.....


Output


NONE


Input


10
.S....S...
..........
...SSS....
..........
..........
...GS.....
....G...G.
..........
......G...
..........


Output


UNIQUE
SSSSSSSSSS
SGGGGGGGGS
SGSSSSSSGS
SGSGGGGSGS
SGSGSSGSGS
SGSGSSGSGS
SGSGGGGSGS
SGSSSSSSGS
SGGGGGGGGS
SSSSSSSSSS


Input


1
.


Output


NONE

Note

For the first test case, Omkar can make the mastapeeces

SSSS

SGGS

SGGS

SSSS

and 

SSGG

SSGG

GGSS

GGSS.

For the second test case, it can be proven that it is impossible for Omkar to add tiles to create a mastapeece.

For the third case, it can be proven that the given mastapeece is the only mastapeece Omkar can create by adding tiles.

For the fourth test case, it's clearly impossible for the only tile in any mosaic Omkar creates to be adjacent to two tiles of the same color, as it will be adjacent to 0 tiles total.

## Interface

Write the whole program in `main.scala` (Scala 3.10 (scala-cli 1.19, offline), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `test split, problem 1586_I. Omkar and Mosaic` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1586/I), via codeforces-or-description2code.); see `NOTICE.md`.
