---
family: corpus
slot: codecontests-39-e-what-has-dirichlet-got-to-do-with-that-java
language: java2
corpus_language: java
revision: 1
base: a063e3fb5afeffe933011c82fb181b9dfbfe16ed
base_files_sha256: a0d77eab15e0fe9bf32d5349d084512e9519df90067316bd20a685134e51c710
cases_sha256: bc932a2d5df60928b6f818e49c2f08a1262827e0b514e4884e0d09675c1c3414
owned: Main.java
licence: CC-BY-4.0
notice: extra/pro/corpus/java2/codecontests-39-e-what-has-dirichlet-got-to-do-with-that-java.base/NOTICE.md
---
tier: pro
PATHS: Main.java
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=java2 source=codecontests/39-e-what-has-dirichlet-got-to-do-with-that kind=spec-impl

# What Has Dirichlet Got to Do with That? (Java)

## The task

You all know the Dirichlet principle, the point of which is that if n boxes have no less than n + 1 items, that leads to the existence of a box in which there are at least two items.

Having heard of that principle, but having not mastered the technique of logical thinking, 8 year olds Stas and Masha invented a game. There are a different boxes and b different items, and each turn a player can either add a new box or a new item. The player, after whose turn the number of ways of putting b items into a boxes becomes no less then a certain given number n, loses. All the boxes and items are considered to be different. Boxes may remain empty.

Who loses if both players play optimally and Stas's turn is first?

Input

The only input line has three integers a, b, n (1 ≤ a ≤ 10000, 1 ≤ b ≤ 30, 2 ≤ n ≤ 10^9) — the initial number of the boxes, the number of the items and the number which constrains the number of ways, respectively. Guaranteed that the initial number of ways is strictly less than n.

Output

Output "Stas" if Masha wins. Output "Masha" if Stas wins. In case of a draw, output "Missing".

Examples

Input

2 2 10


Output

Masha


Input

5 5 16808


Output

Masha


Input

3 1 4


Output

Stas


Input

1 4 10


Output

Missing

Note

In the second example the initial number of ways is equal to 3125. 

  * If Stas increases the number of boxes, he will lose, as Masha may increase the number of boxes once more during her turn. After that any Stas's move will lead to defeat. 
  * But if Stas increases the number of items, then any Masha's move will be losing.

## Interface

Write the whole program in `Main.java` (Java 21 (javac --release 21), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 39_E. What Has Dirichlet Got to Do with That?` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/39/E), via codeforces-or-description2code.); see `NOTICE.md`.
