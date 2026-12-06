---
family: corpus
slot: codecontests-1081-h-palindromic-magic-lua
language: lua2
corpus_language: lua
revision: 1
base: 7d4147bbd340ed8e5b8d06bdd4f487b52b70e963
base_files_sha256: 01f5e24f2c11b2ec6a2e512c413af6963c0b3d7fb749dc913f292d7d6affe16a
cases_sha256: a87d0ef4491d36a6a99d945de7a5c101826d8f946c4299acac54b0e4577290b7
owned: main.lua
licence: CC-BY-4.0
notice: extra/heavy/corpus/lua2/codecontests-1081-h-palindromic-magic-lua.base/NOTICE.md
---
tier: pro
PATHS: main.lua
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lua2 source=codecontests/1081-h-palindromic-magic kind=spec-impl

# Palindromic Magic (Lua)

After learning some fancy algorithms about palindromes, Chouti found palindromes very interesting, so he wants to challenge you with this problem.

Chouti has got two strings A and B. Since he likes [palindromes](https://en.wikipedia.org/wiki/Palindrome), he would like to pick a as some non-empty palindromic substring of A and b as some non-empty palindromic substring of B. Concatenating them, he will get string ab.

Chouti thinks strings he could get this way are interesting, so he wants to know how many different strings he can get.

Input

The first line contains a single string A (1 ≤ |A| ≤ 2 ⋅ 10^5).

The second line contains a single string B (1 ≤ |B| ≤ 2 ⋅ 10^5).

Strings A and B contain only lowercase English letters.

Output

The first and only line should contain a single integer — the number of possible strings.

Examples

Input

aa
aba


Output

6


Input

aaba
abaa


Output

15

Note

In the first example, attainable strings are 

  * "a" + "a" = "aa", 
  * "aa" + "a" = "aaa", 
  * "aa" + "aba" = "aaaba", 
  * "aa" + "b" = "aab", 
  * "a" + "aba" = "aaba", 
  * "a" + "b" = "ab". 



In the second example, attainable strings are "aa", "aaa", "aaaa", "aaaba", "aab", "aaba", "ab", "abaa", "abaaa", "abaaba", "abab", "ba", "baa", "baba", "bb".

Notice that though "a"+"aa"="aa"+"a"="aaa", "aaa" will only be counted once.

## Interface

Write the whole Lua program in `main.lua`. Read the input from standard input. Print the answer to standard output. The judge compares whitespace-separated tokens. Use only the standard library. Edit only the file listed in PATHS.

## Checking

Run `python3 tests/check.py` to check the published examples.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1081/H), via codeforces-or-description2code. See `NOTICE.md`.
