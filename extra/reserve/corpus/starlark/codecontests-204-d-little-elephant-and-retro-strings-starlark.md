---
family: corpus
slot: codecontests-204-d-little-elephant-and-retro-strings-starlark
language: starlark
corpus_language: starlark
revision: 1
base: 86b1c5e18289e0bebae0b51e391a3dcba9ce3bf0
base_files_sha256: d1c7a52d8eb42f9335c73ca758605f388eb12578fabbabcf9b33055e914f74bd
cases_sha256: 6bc7a6322a90f0e37059472e2c4efded057a6145ba22bf6d8bcebd5f3546b5e1
owned: main.star
licence: CC-BY-4.0
notice: extra/reserve/corpus/starlark/codecontests-204-d-little-elephant-and-retro-strings-starlark.base/NOTICE.md
---
tier: pro
PATHS: main.star
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=starlark source=codecontests/204-d-little-elephant-and-retro-strings kind=spec-impl

# Little Elephant and Retro Strings (Starlark)

## The task

The Little Elephant has found a ragged old black-and-white string s on the attic.

The characters of string s are numbered from the left to the right from 1 to |s|, where |s| is the length of the string. Let's denote the i-th character of string s as si. As the string is black-and-white, each character of the string is either letter "B", or letter "W". Unfortunately, the string is very old and some characters are damaged. The damaged positions are denoted as "X".

The Little Elephant in determined to restore the string and hang it on the wall. For that he needs to replace each character "X" by a "B" or a "W". The string must look good on the wall, so it must be beautiful. The Little Elephant considers a string beautiful if it has two non-intersecting substrings of a given length k, such that the left one fully consists of characters "B", and the right one fully consists of characters "W". More formally, there are four integers a, b, c, d (1 ≤ a ≤ b < c ≤ d ≤ |s|; b - a + 1 = d - c + 1 = k) such that si = "B" (a ≤ i ≤ b) and sj = "W" (c ≤ j ≤ d). 

Help the Little Elephant find the number of different beautiful strings he can obtain from string s. Two strings are considered different if there is such position, where the character in the first string differs from the corresponding character in the second string. If this string doesn't contain characters «X» and it is already beautiful — the answer is 1.

As the answer can be rather large, print it modulo 1000000007 (10^9 + 7).

Input

The first line contains two space-separated integers n and k (1 ≤ k ≤ n ≤ 10^6). The second line contains string s. String s has length n and only consists of characters "W", "B" and "X".

Output

On a single line print an integer — the answer to the problem modulo 1000000007 (10^9 + 7).

Examples

Input

3 2
XXX


Output

0


Input

4 2
XXXX


Output

1


Input

10 2
XXBXXWXXXX


Output

166

## Interface

Write the whole program in `main.star` (Starlark (go.starlark.net, pinned), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) runs your program on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 204_D. Little Elephant and Retro Strings` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/204/D), via codeforces-or-description2code.); see `NOTICE.md`.
