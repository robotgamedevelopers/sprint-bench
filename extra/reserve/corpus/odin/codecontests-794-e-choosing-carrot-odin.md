---
family: corpus
slot: codecontests-794-e-choosing-carrot-odin
language: odin
corpus_language: odin
revision: 1
base: 67f2fce085829b8a0438fc422850c0211875a91d
base_files_sha256: 0916c21fe572fdea4fe8fd6ca720544012b5ded3a0a3f160bce879d5096b106c
cases_sha256: 18e8b75980778e40f48764f9e38d34099dcb1795d68e74b027ee8913708784e0
owned: main/main.odin
licence: CC-BY-4.0
notice: extra/reserve/corpus/odin/codecontests-794-e-choosing-carrot-odin.base/NOTICE.md
---
tier: pro
PATHS: main/main.odin
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=odin source=codecontests/794-e-choosing-carrot kind=spec-impl

# Choosing Carrot (Odin)

## The task

Oleg the bank client and Igor the analyst are arguing again. This time, they want to pick a gift as a present for their friend, ZS the coder. After a long thought, they decided that their friend loves to eat carrots the most and thus they want to pick the best carrot as their present.

There are n carrots arranged in a line. The i-th carrot from the left has juiciness ai. Oleg thinks ZS loves juicy carrots whereas Igor thinks that he hates juicy carrots. Thus, Oleg would like to maximize the juiciness of the carrot they choose while Igor would like to minimize the juiciness of the carrot they choose.

To settle this issue, they decided to play a game again. Oleg and Igor take turns to play the game. In each turn, a player can choose a carrot from either end of the line, and eat it. The game ends when only one carrot remains. Oleg moves first. The last remaining carrot will be the carrot that they will give their friend, ZS.

Oleg is a sneaky bank client. When Igor goes to a restroom, he performs k moves before the start of the game. Each move is the same as above (eat a carrot from either end of the line). After Igor returns, they start the game with Oleg still going first. 

Oleg wonders: for each k such that 0 ≤ k ≤ n - 1, what is the juiciness of the carrot they will give to ZS if he makes k extra moves beforehand and both players play optimally?

Input

The first line of input contains a single integer n (1 ≤ n ≤ 3·10^5) — the total number of carrots.

The next line contains n space-separated integers a1, a2, ..., an (1 ≤ ai ≤ 10^9). Here ai denotes the juiciness of the i-th carrot from the left of the line.

Output

Output n space-separated integers x0, x1, ..., xn - 1. Here, xi denotes the juiciness of the carrot the friends will present to ZS if k = i.

Examples

Input

4
1 2 3 5


Output

3 3 5 5


Input

5
1000000000 1000000000 1000000000 1000000000 1


Output

1000000000 1000000000 1000000000 1000000000 1000000000

Note

For the first example, 

When k = 0, one possible optimal game is as follows:

  * Oleg eats the carrot with juiciness 1.
  * Igor eats the carrot with juiciness 5.
  * Oleg eats the carrot with juiciness 2.
  * The remaining carrot has juiciness 3.



When k = 1, one possible optimal play is as follows:

  * Oleg eats the carrot with juiciness 1 beforehand.
  * Oleg eats the carrot with juiciness 2.
  * Igor eats the carrot with juiciness 5.
  * The remaining carrot has juiciness 3.



When k = 2, one possible optimal play is as follows:

  * Oleg eats the carrot with juiciness 1 beforehand.
  * Oleg eats the carrot with juiciness 2 beforehand.
  * Oleg eats the carrot with juiciness 3.
  * The remaining carrot has juiciness 5.



When k = 3, one possible optimal play is as follows:

  * Oleg eats the carrot with juiciness 1 beforehand.
  * Oleg eats the carrot with juiciness 2 beforehand.
  * Oleg eats the carrot with juiciness 3 beforehand.
  * The remaining carrot has juiciness 5.



Thus, the answer is 3, 3, 5, 5.

For the second sample, Oleg can always eat the carrot with juiciness 1 since he always moves first. So, the remaining carrot will always have juiciness 1000000000.

## Interface

Write the whole program in `main/main.odin` (Odin dev-2026-11a, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 794_E. Choosing Carrot` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/794/E), via codeforces-or-description2code.); see `NOTICE.md`.
