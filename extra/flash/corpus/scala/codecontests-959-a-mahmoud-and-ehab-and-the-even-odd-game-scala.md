---
family: corpus
slot: codecontests-959-a-mahmoud-and-ehab-and-the-even-odd-game-scala
language: scala
corpus_language: scala
revision: 1
base: 931996d9997e51300907bc32ce5e1f097a6162a5
base_files_sha256: 8fe5b5a9c971d14114d553aabac430f28ee5c07162baba062cebf7fbb4b0ac7e
cases_sha256: 89dafb56dc593ce676bfca53106ce83375304db78ab795604b606dc1774cb0f3
owned: main.scala
licence: CC-BY-4.0
notice: extra/flash/corpus/scala/codecontests-959-a-mahmoud-and-ehab-and-the-even-odd-game-scala.base/NOTICE.md
---
tier: flash
PATHS: main.scala
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=scala source=codecontests/959-a-mahmoud-and-ehab-and-the-even-odd-game kind=spec-impl

# Mahmoud and Ehab and the even-odd game (Scala)

## The task

Mahmoud and Ehab play a game called the even-odd game. Ehab chooses his favorite integer n and then they take turns, starting from Mahmoud. In each player's turn, he has to choose an integer a and subtract it from n such that:

  * 1 ≤ a ≤ n. 
  * If it's Mahmoud's turn, a has to be even, but if it's Ehab's turn, a has to be odd. 



If the current player can't choose any number satisfying the conditions, he loses. Can you determine the winner if they both play optimally?

Input

The only line contains an integer n (1 ≤ n ≤ 10^9), the number at the beginning of the game.

Output

Output "Mahmoud" (without quotes) if Mahmoud wins and "Ehab" (without quotes) otherwise.

Examples

Input

1


Output

Ehab

Input

2


Output

Mahmoud

Note

In the first sample, Mahmoud can't choose any integer a initially because there is no positive even integer less than or equal to 1 so Ehab wins.

In the second sample, Mahmoud has to choose a = 2 and subtract it from n. It's Ehab's turn and n = 0. There is no positive odd integer less than or equal to 0 so Mahmoud wins.

## Interface

Write the whole program in `main.scala` (Scala 3.10 (scala-cli 1.19, offline), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 959_A. Mahmoud and Ehab and the even-odd game` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/959/A), via codeforces-or-description2code.); see `NOTICE.md`.
