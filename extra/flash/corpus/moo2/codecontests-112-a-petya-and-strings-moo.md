---
family: corpus
slot: codecontests-112-a-petya-and-strings-moo
language: moo2
corpus_language: moo
revision: 1
base: 60d87220abbd47a1097793f4eadcb1ca83effb23
base_files_sha256: c2b2663993875e307d90b88a33db1d2c46f55034abc237ca8b2bafdda0ec2e21
cases_sha256: 6404b3ac79ae3e41bd4102c6cda6100b52160cbbfb764eb02c3a877d5c0c426d
owned: main.moo
licence: CC-BY-4.0
notice: extra/flash/corpus/moo2/codecontests-112-a-petya-and-strings-moo.base/NOTICE.md
---
tier: pro
PATHS: main.moo
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=moo2 source=codecontests/112-a-petya-and-strings kind=spec-impl

# Petya and Strings (Moo)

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

Write the whole program in `main.moo` (Moo 1.3, standard library only). It receives the input bytes in lower-case hexadecimal as its first program vararg. Write the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

Run `python3 tests/check.py`. Edit only `main.moo`.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/112/A), via codeforces-or-description2code. See `NOTICE.md`.
