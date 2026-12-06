---
family: corpus
slot: codecontests-659-e-new-reform-java
language: java2
corpus_language: java
revision: 1
base: 6b010d0283e4cda9e74d342a6ba55ce4d866d8b6
base_files_sha256: 8eb1a7955e2580bb29a47d88517b5f8115af04d2b719ba3958559b667bd0baa4
cases_sha256: cd509bcf477f42d6410859ab904d87f74652bf46467c86565f8f4814daf0ce6a
owned: Main.java
licence: CC-BY-4.0
notice: extra/reserve/corpus/java2/codecontests-659-e-new-reform-java.base/NOTICE.md
---
tier: pro
PATHS: Main.java
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=java2 source=codecontests/659-e-new-reform kind=spec-impl

# New Reform (Java)

## The task

Berland has n cities connected by m bidirectional roads. No road connects a city to itself, and each pair of cities is connected by no more than one road. It is not guaranteed that you can get from any city to any other one, using only the existing roads.

The President of Berland decided to make changes to the road system and instructed the Ministry of Transport to make this reform. Now, each road should be unidirectional (only lead from one city to another).

In order not to cause great resentment among residents, the reform needs to be conducted so that there can be as few separate cities as possible. A city is considered separate, if no road leads into it, while it is allowed to have roads leading from this city.

Help the Ministry of Transport to find the minimum possible number of separate cities after the reform.

Input

The first line of the input contains two positive integers, n and m — the number of the cities and the number of roads in Berland (2 ≤ n ≤ 100 000, 1 ≤ m ≤ 100 000). 

Next m lines contain the descriptions of the roads: the i-th road is determined by two distinct integers xi, yi (1 ≤ xi, yi ≤ n, xi ≠ yi), where xi and yi are the numbers of the cities connected by the i-th road.

It is guaranteed that there is no more than one road between each pair of cities, but it is not guaranteed that from any city you can get to any other one, using only roads.

Output

Print a single integer — the minimum number of separated cities after the reform.

Examples

Input

4 3
2 1
1 3
4 3


Output

1


Input

5 5
2 1
1 3
2 3
2 5
4 3


Output

0


Input

6 5
1 2
2 3
4 5
4 6
5 6


Output

1

Note

In the first sample the following road orientation is allowed: <image>, <image>, <image>.

The second sample: <image>, <image>, <image>, <image>, <image>.

The third sample: <image>, <image>, <image>, <image>, <image>.

## Interface

Write the whole program in `Main.java` (Java 21 (javac --release 21), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 659_E. New Reform` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/659/E), via codeforces-or-description2code.); see `NOTICE.md`.
