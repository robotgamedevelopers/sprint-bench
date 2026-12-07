---
family: corpus
slot: codecontests-743-a-vladik-and-flights-odin
language: odin
corpus_language: odin
revision: 1
base: c7bf97d12a19c217f03f68309554a9b34052a180
base_files_sha256: 80197d37464ed884c1a2fc61a15f9670305b4c2fb48d5878aa4332296ad7d544
cases_sha256: 120f3eed1ab0e24f22f7e2261771716dd0a4c11acce2c5d40ce3142630f873fd
owned: main/main.odin
licence: CC-BY-4.0
notice: extra/reserve/corpus/odin/codecontests-743-a-vladik-and-flights-odin.base/NOTICE.md
---
tier: flash
PATHS: main/main.odin
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=odin source=codecontests/743-a-vladik-and-flights kind=spec-impl

# Vladik and flights (Odin)

## The task

Vladik is a competitive programmer. This year he is going to win the International Olympiad in Informatics. But it is not as easy as it sounds: the question Vladik face now is to find the cheapest way to get to the olympiad.

Vladik knows n airports. All the airports are located on a straight line. Each airport has unique id from 1 to n, Vladik's house is situated next to the airport with id a, and the place of the olympiad is situated next to the airport with id b. It is possible that Vladik's house and the place of the olympiad are located near the same airport. 

To get to the olympiad, Vladik can fly between any pair of airports any number of times, but he has to start his route at the airport a and finish it at the airport b.

Each airport belongs to one of two companies. The cost of flight from the airport i to the airport j is zero if both airports belong to the same company, and |i - j| if they belong to different companies.

Print the minimum cost Vladik has to pay to get to the olympiad.

Input

The first line contains three integers n, a, and b (1 ≤ n ≤ 10^5, 1 ≤ a, b ≤ n) — the number of airports, the id of the airport from which Vladik starts his route and the id of the airport which he has to reach. 

The second line contains a string with length n, which consists only of characters 0 and 1. If the i-th character in this string is 0, then i-th airport belongs to first company, otherwise it belongs to the second.

Output

Print single integer — the minimum cost Vladik has to pay to get to the olympiad.

Examples

Input

4 1 4
1010


Output

1

Input

5 5 2
10110


Output

0

Note

In the first example Vladik can fly to the airport 2 at first and pay |1 - 2| = 1 (because the airports belong to different companies), and then fly from the airport 2 to the airport 4 for free (because the airports belong to the same company). So the cost of the whole flight is equal to 1. It's impossible to get to the olympiad for free, so the answer is equal to 1. 

In the second example Vladik can fly directly from the airport 5 to the airport 2, because they belong to the same company.

## Interface

Write the whole program in `main/main.odin` (Odin dev-2026-11a, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 743_A. Vladik and flights` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/743/A), via codeforces-or-description2code.); see `NOTICE.md`.
