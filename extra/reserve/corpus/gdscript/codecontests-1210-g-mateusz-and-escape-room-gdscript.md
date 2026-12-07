---
family: corpus
slot: codecontests-1210-g-mateusz-and-escape-room-gdscript
language: gdscript
corpus_language: gdscript
revision: 1
base: 51c456a344038b97a01acc4dc1d0d6500fe0af50
base_files_sha256: f87a046552ad1ae2548136ce43678158e5484dcd44bf57a514e95dea1405c8e9
cases_sha256: dda33deb94cc6a4159f990e0e3b59f4c613f8ef09e0bcde2cb72c1d0d2f051f7
owned: main.gd
licence: CC-BY-4.0
notice: extra/reserve/corpus/gdscript/codecontests-1210-g-mateusz-and-escape-room-gdscript.base/NOTICE.md
---
tier: frontier
PATHS: main.gd
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=gdscript source=codecontests/1210-g-mateusz-and-escape-room kind=spec-impl

# Mateusz and Escape Room (GDScript)

## The task

Mateusz likes to travel! However, on his 42nd visit to Saint Computersburg there is not much left to sightsee. That's why he decided to go to an escape room with his friends!

The team has solved all riddles flawlessly. There is only one riddle remaining — a huge circular table! There are n weighing scales lying on top of the table, distributed along the circle. Each scale is adjacent to exactly two other scales: for each i ∈ \{1, 2, ..., n-1\}, the i-th and the (i+1)-th scales are adjacent to each other, as well as the first and the n-th scale.

The i-th scale initially contains a_i heavy coins. Mateusz can perform moves — each move consists of fetching a single coin from one scale and putting it on any adjacent scale.

It turns out that the riddle will be solved when there is a specific amount of coins on each of the scales. Specifically, each scale has parameters l_i and r_i. If each coin lies on a single scale and for each i, the i-th scale contains at least l_i and at most r_i coins, the riddle will be solved and Mateusz's team will win!

Mateusz is aiming for the best possible time. Therefore, he wants to solved the riddle as quickly as possible. What is the minimum possible number of moves required to fulfill all the conditions?

Input

The first line contains an integer n (3 ≤ n ≤ 35 000) — the number of weighing scales in the circle.

The following n lines describe the scales. The i-th of these lines describes the i-th scale and consists of three integers a_i, l_i, r_i (0 ≤ a_i ≤ 35 000, 0 ≤ l_i ≤ r_i ≤ 35 000).

It's guaranteed that the riddle is solvable, that is, ∑_{i=1}^n l_i ≤ ∑_{i=1}^n a_i ≤ ∑_{i=1}^n r_i.

Output

Output one integer — the minimum number of operations required to solve the riddle.

Examples

Input


5
0 2 3
1 2 3
4 3 3
4 3 3
4 3 3


Output


4


Input


3
0 1 2
3 0 3
1 0 0


Output


1


Input


4
1 0 2
3 3 3
4 0 4
5 3 5


Output


0

## Interface

Write the whole program in `main.gd` (GDScript (Godot 4.7.2 headless), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 7000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1210_G. Mateusz and Escape Room` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1210/G), via codeforces-or-description2code.); see `NOTICE.md`.
