---
family: corpus
slot: codecontests-112-a-petya-and-strings-lua
language: lua2
corpus_language: lua
revision: 1
base: 4b2b448f4454f8ad38dc8fa8af76eb7a48ba49f2
base_files_sha256: 104bab3ef0e965798910807403050ba8792d2beed8c991807cb3b01dd6547b66
cases_sha256: 5323fcecfae4c6d37f42b2eeb732a3ab5af533f81be4d5e17b32b2e37c4521f4
owned: main.lua
licence: CC-BY-4.0
notice: extra/flash/corpus/lua2/codecontests-112-a-petya-and-strings-lua.base/NOTICE.md
---
tier: flash
PATHS: main.lua
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lua2 source=codecontests/112-a-petya-and-strings kind=spec-impl

# Petya and Strings (Lua)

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

Write the whole program in `main.lua` (Lua 5.4, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

Run `python3 tests/check.py`. Edit only `main.lua`.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/112/A), via codeforces-or-description2code. See `NOTICE.md`.
