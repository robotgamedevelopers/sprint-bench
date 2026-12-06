---
family: corpus
slot: codecontests-476-a-dreamoon-and-stairs-csharp
language: csharp2
corpus_language: csharp
revision: 1
base: 359e3e0e35e824404f3286d0ef1c1ebc1f3377b4
base_files_sha256: f3c2aab4d63dc77e5a62be31d2503ac89bbedb90168ca057ecfd29598bc57ca8
cases_sha256: f87989761da576db2260c4560595d0fe95a5dd40bd363b8bc98e8f8d06c0a299
owned: Program.cs
licence: CC-BY-4.0
notice: extra/flash/corpus/csharp2/codecontests-476-a-dreamoon-and-stairs-csharp.base/NOTICE.md
---
tier: flash
PATHS: Program.cs
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=csharp2 source=codecontests/476-a-dreamoon-and-stairs kind=spec-impl

# Dreamoon and Stairs (C#)

## The task

Dreamoon wants to climb up a stair of n steps. He can climb 1 or 2 steps at each move. Dreamoon wants the number of moves to be a multiple of an integer m. 

What is the minimal number of moves making him climb to the top of the stairs that satisfies his condition?

Input

The single line contains two space separated integers n, m (0 < n ≤ 10000, 1 < m ≤ 10).

Output

Print a single integer — the minimal number of moves being a multiple of m. If there is no way he can climb satisfying condition print  - 1 instead.

Examples

Input

10 2


Output

6


Input

3 5


Output

-1

Note

For the first sample, Dreamoon could climb in 6 moves with following sequence of steps: {2, 2, 2, 2, 1, 1}.

For the second sample, there are only three valid sequence of steps {2, 1}, {1, 2}, {1, 1, 1} with 2, 2, and 3 steps respectively. All these numbers are not multiples of 5.

## Interface

Write the whole program in `Program.cs` (C# (.NET SDK 10, console app, no packages), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 476_A. Dreamoon and Stairs` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/476/A), via codeforces-or-description2code.); see `NOTICE.md`.
