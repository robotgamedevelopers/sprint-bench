---
family: corpus
slot: codecontests-112-a-petya-and-strings-lobster
language: lobster2
corpus_language: lobster
revision: 1
base: 8b52cb3fd08fff9d57c9275bfb5cc2834a77c7ac
base_files_sha256: 3300cf674dd44eb5d755ae7fa28bc9affb6f86393c1a92fdb2d7d965ab452d3f
cases_sha256: ada66a03d5bffeed747c53c35b6cec9549f6af74801e6f756b97c0773a634776
owned: main.lobster
licence: CC-BY-4.0
notice: extra/flash/corpus/lobster2/codecontests-112-a-petya-and-strings-lobster.base/NOTICE.md
---
tier: flash
PATHS: main.lobster
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lobster2 source=codecontests/112-a-petya-and-strings kind=spec-impl

# Petya and Strings (Lobster)

Little Petya loves presents. His mum bought him two strings of the same size for his birthday. The strings consist of uppercase and lowercase Latin letters. Now Petya wants to compare those two strings lexicographically. The letters' case does not matter, that is an uppercase letter is considered equivalent to the corresponding lowercase letter. Help Petya perform the comparison.

Input

Each of the first two lines contains a bought string. The strings' lengths range from 1 to 100 inclusive. It is guaranteed that the strings are of the same length and also consist of uppercase and lowercase Latin letters.

Output

If the first string is less than the second one, print "-1". If the second string is less than the first one, print "1". If the strings are equal, print "0". Note that the letters' case is not taken into consideration when the strings are compared.

Examples

Input

aaaa
aaaA


Output

0


Input

abs
Abz


Output

-1


Input

abcdefg
AbCdEfF


Output

1

Note

If you want more formal information about the lexicographical order (also known as the "dictionary order" or "alphabetical order"), you can visit the following site:

  * http://en.wikipedia.org/wiki/Lexicographical_order

## Interface

Write the whole program in `main.lobster` (Lobster v2026.8, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

Run `python3 tests/check.py`. Edit only `main.lobster`.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/112/A), via codeforces-or-description2code. See `NOTICE.md`.
