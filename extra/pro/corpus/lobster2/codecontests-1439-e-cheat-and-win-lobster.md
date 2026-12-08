---
family: corpus
slot: codecontests-1439-e-cheat-and-win-lobster
language: lobster2
corpus_language: lobster
revision: 1
base: 95dd2ab9770b7b74814cae28c546dc0ebfd0ce82
base_files_sha256: 45a56a3e00129be69200855bce19b333ffcc5894eed36b4af8d8415de042fe6b
cases_sha256: d297b9b841a1b1b9494bc9d0d7087ffa8d0db094daab8b444b7db3972f9013da
owned: main.lobster
licence: CC-BY-4.0
notice: extra/pro/corpus/lobster2/codecontests-1439-e-cheat-and-win-lobster.base/NOTICE.md
---
tier: pro
PATHS: main.lobster
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lobster2 source=codecontests/1439-e-cheat-and-win kind=spec-impl

# Cheat and Win (Lobster)

Let's consider a (10^9+1) × (10^9+1) field. The rows are numbered with integers from 0 to 10^9 and the columns are numbered with integers from 0 to 10^9. Let's define as (x, y) the cell located in the x-th row and y-th column.

Let's call a cell (x, y) good if x \& y = 0, there \& is the [bitwise and](https://en.wikipedia.org/wiki/Bitwise_operation#AND) operation.

Let's build a graph where vertices will be all good cells of the field and we will make an edge between all pairs of adjacent by side good cells. It can be proved that this graph will be a tree — connected graph without cycles. Let's hang this tree on vertex (0, 0), so we will have a rooted tree with root (0, 0).

Two players will play the game. Initially, some good cells are black and others are white. Each player on his turn chooses a black good cell and a subset of its ancestors (possibly empty) and inverts their colors (from white to black and vice versa). The player who can't move (because all good cells are white) loses. It can be proved that the game is always finite.

Initially, all cells are white. You are given m pairs of cells. For each pair color all cells in a simple path between them as black. Note that we do not invert their colors, we paint them black.

Sohrab and Mashtali are going to play this game. Sohrab is the first player and Mashtali is the second.

Mashtali wants to win and decided to cheat. He can make the following operation multiple times before the game starts: choose a cell and invert colors of all vertices on the path between it and the root of the tree.

Mammad who was watching them wondered: "what is the minimum number of operations Mashtali should do to have a winning strategy?".

Find the answer to this question for the initial painting of the tree. It can be proved that at least one possible way to cheat always exists.

Input

The first line contains one integer m (1 ≤ m ≤ 10^5).

Each of the next m lines contains four integers x_{1}, y_{1}, x_{2}, y_{2} (0 ≤ x_i, y_i ≤ 10^9, x_i \& y_i = 0). You should color all cells on the path between vertices (x_1, y_1) and (x_2, y_2) as black.

Output

Print a single integer — the minimum number of cheating operations the second player can do.

Examples

Input


1
7 0 0 7


Output


1


Input


3
1 2 3 4
3 4 1 2
2 1 3 4


Output


3


Input


2
0 1 0 8
1 0 8 0


Output


0

Note

In the first test, you can make one cheating operation with the root of the tree. After that, the second player can win because he can use a symmetric strategy.

In the second test, you can make cheating operations with cells (0, 2), (0, 0), (3, 4).

In the third test, the second player already has the winning strategy and doesn't need to make any cheating operations.

## Interface

Write the whole Lobster program in `main.lobster`. Read the input from standard input. Print the answer to standard output. The judge compares whitespace-separated tokens. Use only the standard library. Edit only the file listed in PATHS.

## Checking

Run `python3 tests/check.py` to check the published examples.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1439/E), via codeforces-or-description2code. See `NOTICE.md`.
