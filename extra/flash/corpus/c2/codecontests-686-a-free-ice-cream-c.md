---
family: corpus
slot: codecontests-686-a-free-ice-cream-c
language: c2
corpus_language: c
revision: 2
base: 4e7c2e2658576dfd66521827e2d9329887fd0df9
base_files_sha256: 28846ed807f17c873982d37505e1c99cbae2950caebc065be044bfed9c6534fd
cases_sha256: 43a475ca71fee8814453cb67f24b1ed3ed10b1e39f9412c4a9beda17497561c2
owned: main.c
licence: CC-BY-4.0
notice: extra/flash/corpus/c2/codecontests-686-a-free-ice-cream-c.base/NOTICE.md
---
tier: flash
PATHS: main.c
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=c2 source=codecontests/686-a-free-ice-cream kind=spec-impl

# Free Ice Cream (C)

## The task

After their adventure with the magic mirror Kay and Gerda have returned home and sometimes give free ice cream to kids in the summer.

At the start of the day they have x ice cream packs. Since the ice cream is free, people start standing in the queue before Kay and Gerda's house even in the night. Each person in the queue wants either to take several ice cream packs for himself and his friends or to give several ice cream packs to Kay and Gerda (carriers that bring ice cream have to stand in the same queue).

If a carrier with d ice cream packs comes to the house, then Kay and Gerda take all his packs. If a child who wants to take d ice cream packs comes to the house, then Kay and Gerda will give him d packs if they have enough ice cream, otherwise the child will get no ice cream at all and will leave in distress.

Kay wants to find the amount of ice cream they will have after all people will leave from the queue, and Gerda wants to find the number of distressed kids.

Input

The first line contains two space-separated integers n and x (1 ≤ n ≤ 1000, 0 ≤ x ≤ 10^9).

Each of the next n lines contains a character '+' or '-', and an integer di, separated by a space (1 ≤ di ≤ 10^9). Record "+ di" in i-th line means that a carrier with di ice cream packs occupies i-th place from the start of the queue, and record "- di" means that a child who wants to take di packs stands in i-th place.

Output

Print two space-separated integers — number of ice cream packs left after all operations, and number of kids that left the house in distress.

Examples

Input

5 7
+ 5
- 10
- 20
+ 40
- 20


Output

22 1


Input

5 17
- 16
- 2
- 98
+ 100
- 98


Output

3 2

Note

Consider the first sample.

  1. Initially Kay and Gerda have 7 packs of ice cream. 
  2. Carrier brings 5 more, so now they have 12 packs. 
  3. A kid asks for 10 packs and receives them. There are only 2 packs remaining. 
  4. Another kid asks for 20 packs. Kay and Gerda do not have them, so the kid goes away distressed. 
  5. Carrier bring 40 packs, now Kay and Gerda have 42 packs. 
  6. Kid asks for 20 packs and receives them. There are 22 packs remaining.

## Interface

Write the whole program in `main.c` (C11 (cc -std=c11), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 686_A. Free Ice Cream` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/686/A), via codeforces-or-description2code.); see `NOTICE.md`.
