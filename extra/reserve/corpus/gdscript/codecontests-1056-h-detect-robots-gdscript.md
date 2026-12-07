---
family: corpus
slot: codecontests-1056-h-detect-robots-gdscript
language: gdscript
corpus_language: gdscript
revision: 1
base: 693cd6e59a92d0185b5466a39858284be37465c8
base_files_sha256: 1b73ba87ec1a5ed478a7e2821447679b2e43756fa01485c067058c63c5672950
cases_sha256: 226ebf3a609664a378ffd92b9215d91ecae9b156c660645029ead578ec4a319e
owned: main.gd
licence: CC-BY-4.0
notice: extra/reserve/corpus/gdscript/codecontests-1056-h-detect-robots-gdscript.base/NOTICE.md
---
tier: frontier
PATHS: main.gd
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=gdscript source=codecontests/1056-h-detect-robots kind=spec-impl

# Detect Robots (GDScript)

## The task

You successfully found poor Arkady near the exit of the station you've perfectly predicted. You sent him home on a taxi and suddenly came up with a question.

There are n crossroads in your city and several bidirectional roads connecting some of them. A taxi ride is a path from some crossroads to another one without passing the same crossroads twice. You have a collection of rides made by one driver and now you wonder if this driver can be a robot or they are definitely a human.

You think that the driver can be a robot if for every two crossroads a and b the driver always chooses the same path whenever he drives from a to b. Note that a and b here do not have to be the endpoints of a ride and that the path from b to a can be different. On the contrary, if the driver ever has driven two different paths from a to b, they are definitely a human.

Given the system of roads and the description of all rides available to you, determine if the driver can be a robot or not.

Input

Each test contains one or more test cases. The first line contains a single integer t (1 ≤ t ≤ 3 ⋅ 10^5) — the number of test cases.

The first line of each test case contains a single integer n (1 ≤ n ≤ 3 ⋅ 10^5) — the number of crossroads in the city.

The next line contains a single integer q (1 ≤ q ≤ 3 ⋅ 10^5) — the number of rides available to you.

Each of the following q lines starts with a single integer k (2 ≤ k ≤ n) — the number of crossroads visited by the driver on this ride. It is followed by k integers c_1, c_2, ..., c_k (1 ≤ c_i ≤ n) — the crossroads in the order the driver visited them. It is guaranteed that all crossroads in one ride are distinct.

It is guaranteed that the sum of values k among all rides of all test cases does not exceed 3 ⋅ 10^5.

It is guaranteed that the sum of values n and the sum of values q doesn't exceed 3 ⋅ 10^5 among all test cases.

Output

Output a single line for each test case.

If the driver can be a robot, output "Robot" in a single line. Otherwise, output "Human".

You can print each letter in any case (upper or lower).

Examples

Input


1
5
2
4 1 2 3 5
3 1 4 3


Output


Human


Input


1
4
4
3 1 2 3
3 2 3 4
3 3 4 1
3 4 1 2


Output


Robot

Note

In the first example it is clear that the driver used two different ways to get from crossroads 1 to crossroads 3. It must be a human.

In the second example the driver always drives the cycle 1 → 2 → 3 → 4 → 1 until he reaches destination.

## Interface

Write the whole program in `main.gd` (GDScript (Godot 4.7.2 headless), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens, ignoring letter case.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1056_H. Detect Robots` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1056/H), via codeforces-or-description2code.); see `NOTICE.md`.
