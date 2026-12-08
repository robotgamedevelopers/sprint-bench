---
family: corpus
slot: codecontests-1271-a-suits-zig
language: zig
corpus_language: zig
revision: 2
base: 9e015292c5454c63b493360426b61e3d54afff08
base_files_sha256: 632f30d6d31bc3177e6e5b7e3f57dae28d4d1d6af742d086beeea47af7111cc6
cases_sha256: 55ae291f94db0637b66e24e07e5d8edaa079676e44cf4d16d9fa31d8cdfcfd5b
owned: main.zig
licence: CC-BY-4.0
notice: extra/flash/corpus/zig/codecontests-1271-a-suits-zig.base/NOTICE.md
---
tier: flash
PATHS: main.zig
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=zig source=codecontests/1271-a-suits kind=spec-impl

# Suits (Zig)

## The task

A new delivery of clothing has arrived today to the clothing store. This delivery consists of a ties, b scarves, c vests and d jackets.

The store does not sell single clothing items — instead, it sells suits of two types:

  * a suit of the first type consists of one tie and one jacket; 
  * a suit of the second type consists of one scarf, one vest and one jacket. 



Each suit of the first type costs e coins, and each suit of the second type costs f coins.

Calculate the maximum possible cost of a set of suits that can be composed from the delivered clothing items. Note that one item cannot be used in more than one suit (though some items may be left unused).

Input

The first line contains one integer a (1 ≤ a ≤ 100 000) — the number of ties.

The second line contains one integer b (1 ≤ b ≤ 100 000) — the number of scarves.

The third line contains one integer c (1 ≤ c ≤ 100 000) — the number of vests.

The fourth line contains one integer d (1 ≤ d ≤ 100 000) — the number of jackets.

The fifth line contains one integer e (1 ≤ e ≤ 1 000) — the cost of one suit of the first type.

The sixth line contains one integer f (1 ≤ f ≤ 1 000) — the cost of one suit of the second type.

Output

Print one integer — the maximum total cost of some set of suits that can be composed from the delivered items. 

Examples

Input


4
5
6
3
1
2


Output


6


Input


12
11
13
20
4
6


Output


102


Input


17
14
5
21
15
17


Output


325

Note

It is possible to compose three suits of the second type in the first example, and their total cost will be 6. Since all jackets will be used, it's impossible to add anything to this set.

The best course of action in the second example is to compose nine suits of the first type and eleven suits of the second type. The total cost is 9 ⋅ 4 + 11 ⋅ 6 = 102.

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

Adapted from deepmind/code_contests `train split, problem 1271_A. Suits` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1271/A), via codeforces-or-description2code.); see `NOTICE.md`.
