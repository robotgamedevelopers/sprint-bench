---
family: corpus
slot: codecontests-471-a-muh-and-sticks-zig
language: zig
corpus_language: zig
revision: 2
base: 2b081a4e6948d82df93f12cae5042804d135bccd
base_files_sha256: 84a16c811908ed947cfdabb166c7d4791ab3635755ca296bbc5c2491d221bcb7
cases_sha256: 7b71f8149a5d0f4f3dc4bbacda11b45320941af180a148d630988a85551d3653
owned: main.zig
licence: CC-BY-4.0
notice: extra/flash/corpus/zig/codecontests-471-a-muh-and-sticks-zig.base/NOTICE.md
---
tier: flash
PATHS: main.zig
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=zig source=codecontests/471-a-muh-and-sticks kind=spec-impl

# MUH and Sticks (Zig)

## The task

Two polar bears Menshykov and Uslada from the St.Petersburg zoo and elephant Horace from the Kiev zoo got six sticks to play with and assess the animals' creativity. Menshykov, Uslada and Horace decided to make either an elephant or a bear from those sticks. They can make an animal from sticks in the following way: 

  * Four sticks represent the animal's legs, these sticks should have the same length. 
  * Two remaining sticks represent the animal's head and body. The bear's head stick must be shorter than the body stick. The elephant, however, has a long trunk, so his head stick must be as long as the body stick. Note that there are no limits on the relations between the leg sticks and the head and body sticks. 



Your task is to find out which animal can be made from the given stick set. The zoo keeper wants the sticks back after the game, so they must never be broken, even bears understand it.

Input

The single line contains six space-separated integers li (1 ≤ li ≤ 9) — the lengths of the six sticks. It is guaranteed that the input is such that you cannot make both animals from the sticks.

Output

If you can make a bear from the given set, print string "Bear" (without the quotes). If you can make an elephant, print string "Elephant" (wıthout the quotes). If you can make neither a bear nor an elephant, print string "Alien" (without the quotes).

Examples

Input

4 2 5 4 4 4


Output

Bear

Input

4 4 5 4 4 5


Output

Elephant

Input

1 2 3 4 5 6


Output

Alien

Note

If you're out of creative ideas, see instructions below which show how to make a bear and an elephant in the first two samples. The stick of length 2 is in red, the sticks of length 4 are in green, the sticks of length 5 are in blue. 

<image>

## Interface

Write the whole program in `main.zig` (Zig 0.17.1, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

The starter reads the complete input into `input.items`. Its I/O context stays alive until the end of main. Short reads, including zero bytes, are permitted. `error.EndOfStream` ends the stream. The supplied starter can be exercised before editing with `python3 tests/check_starter_input.py`.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 471_A. MUH and Sticks` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/471/A), via codeforces-or-description2code.); see `NOTICE.md`.
