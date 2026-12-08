---
family: corpus
slot: codecontests-1335-a-candies-and-two-sisters-csharp
language: csharp2
corpus_language: csharp
revision: 1
base: 39d0779285401b2f58e10b81ea60660821700b98
base_files_sha256: 94780f41305a6069cb96fe047093793b74a25c492b580ebc8a7308c22cee0915
cases_sha256: 8a6937714d776db66c0a0cc5983cc09d31dc2772589bfb0b31c87e5e1079d356
owned: Program.cs
licence: CC-BY-4.0
notice: extra/flash/corpus/csharp2/codecontests-1335-a-candies-and-two-sisters-csharp.base/NOTICE.md
---
tier: flash
PATHS: Program.cs
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=csharp2 source=codecontests/1335-a-candies-and-two-sisters kind=spec-impl

# Candies and Two Sisters (C#)

## The task

There are two sisters Alice and Betty. You have n candies. You want to distribute these n candies between two sisters in such a way that:

  * Alice will get a (a > 0) candies; 
  * Betty will get b (b > 0) candies; 
  * each sister will get some integer number of candies; 
  * Alice will get a greater amount of candies than Betty (i.e. a > b); 
  * all the candies will be given to one of two sisters (i.e. a+b=n). 



Your task is to calculate the number of ways to distribute exactly n candies between sisters in a way described above. Candies are indistinguishable.

Formally, find the number of ways to represent n as the sum of n=a+b, where a and b are positive integers and a>b.

You have to answer t independent test cases.

Input

The first line of the input contains one integer t (1 ≤ t ≤ 10^4) — the number of test cases. Then t test cases follow.

The only line of a test case contains one integer n (1 ≤ n ≤ 2 ⋅ 10^9) — the number of candies you have.

Output

For each test case, print the answer — the number of ways to distribute exactly n candies between two sisters in a way described in the problem statement. If there is no way to satisfy all the conditions, print 0.

Example

Input


6
7
1
2
3
2000000000
763243547


Output


3
0
0
1
999999999
381621773

Note

For the test case of the example, the 3 possible ways to distribute candies are:

  * a=6, b=1; 
  * a=5, b=2; 
  * a=4, b=3.

## Interface

Write the whole program in `Program.cs` (C# (.NET SDK 10, console app, no packages), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1335_A. Candies and Two Sisters` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1335/A), via codeforces-or-description2code.); see `NOTICE.md`.
