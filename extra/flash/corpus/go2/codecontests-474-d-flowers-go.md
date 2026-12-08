---
family: corpus
slot: codecontests-474-d-flowers-go
language: go2
corpus_language: go
revision: 1
base: 6fa110ed0b721dfa8ec421c0cb584fe0836ba2dd
base_files_sha256: 92c233031758feb1f538a2c3db2ecb2ea4360847f4f9c3a8ebb756db70af350c
cases_sha256: 544c42cd0fa43925909fe5bab09aa208c747b9c733d20983cd87d63d50ccf67b
owned: main.go
licence: CC-BY-4.0
notice: extra/flash/corpus/go2/codecontests-474-d-flowers-go.base/NOTICE.md
---
tier: pro
PATHS: main.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=codecontests/474-d-flowers kind=spec-impl

# Flowers (Go)

## The task

We saw the little game Marmot made for Mole's lunch. Now it's Marmot's dinner time and, as we all know, Marmot eats flowers. At every dinner he eats some red and white flowers. Therefore a dinner can be represented as a sequence of several flowers, some of them white and some of them red.

But, for a dinner to be tasty, there is a rule: Marmot wants to eat white flowers only in groups of size k.

Now Marmot wonders in how many ways he can eat between a and b flowers. As the number of ways could be very large, print it modulo 1000000007 (10^9 + 7).

Input

Input contains several test cases.

The first line contains two integers t and k (1 ≤ t, k ≤ 10^5), where t represents the number of test cases.

The next t lines contain two integers ai and bi (1 ≤ ai ≤ bi ≤ 10^5), describing the i-th test.

Output

Print t lines to the standard output. The i-th line should contain the number of ways in which Marmot can eat between ai and bi flowers at dinner modulo 1000000007 (10^9 + 7).

Examples

Input

3 2
1 3
2 3
4 4


Output

6
5
5

Note

  * For K = 2 and length 1 Marmot can eat (R). 
  * For K = 2 and length 2 Marmot can eat (RR) and (WW). 
  * For K = 2 and length 3 Marmot can eat (RRR), (RWW) and (WWR). 
  * For K = 2 and length 4 Marmot can eat, for example, (WWWW) or (RWWR), but for example he can't eat (WWWR).

## Interface

Write the whole program in `main.go` (Go 1.26, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1500 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 474_D. Flowers` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/474/D), via codeforces-or-description2code.); see `NOTICE.md`.
