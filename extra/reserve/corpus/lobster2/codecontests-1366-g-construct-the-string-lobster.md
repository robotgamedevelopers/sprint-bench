---
family: corpus
slot: codecontests-1366-g-construct-the-string-lobster
language: lobster2
corpus_language: lobster
revision: 1
base: 78c20999c636f87922202daeab01562092801911
base_files_sha256: b937eedcfa539aae740afa8d69b3890a5090d7ed11694bad3844a19b3f50ddbb
cases_sha256: bf1959a9742e9dfa30985cd4a7cc827ea0ebb56809f0e86568c3bee48711528e
owned: main.lobster
licence: CC-BY-4.0
notice: extra/reserve/corpus/lobster2/codecontests-1366-g-construct-the-string-lobster.base/NOTICE.md
---
tier: pro
PATHS: main.lobster
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lobster2 source=codecontests/1366-g-construct-the-string kind=spec-impl

# Construct the String (Lobster)

Let's denote the function f(s) that takes a string s consisting of lowercase Latin letters and dots, and returns a string consisting of lowercase Latin letters as follows:

  1. let r be an empty string; 
  2. process the characters of s from left to right. For each character c, do the following: if c is a lowercase Latin letter, append c at the end of the string r; otherwise, delete the last character from r (if r is empty before deleting the last character — the function crashes); 
  3. return r as the result of the function. 



You are given two strings s and t. You have to delete the minimum possible number of characters from s so that f(s) = t (and the function does not crash). Note that you aren't allowed to insert new characters into s or reorder the existing ones.

Input

The input consists of two lines: the first one contains s — a string consisting of lowercase Latin letters and dots, the second one contains t — a string consisting of lowercase Latin letters (1 ≤ |t| ≤ |s| ≤ 10000).

Additional constraint on the input: it is possible to remove some number of characters from s so that f(s) = t.

Output

Print one integer — the minimum possible number of characters you have to delete from s so f(s) does not crash and returns t as the result of the function.

Examples

Input


a.ba.b.
abb


Output


2


Input


.bbac..a.c.cd
bacd


Output


3


Input


c..code..c...o.d.de
code


Output


3

## Interface

Write the whole Lobster program in `main.lobster`. Read the input from standard input. Print the answer to standard output. The judge compares whitespace-separated tokens. Use only the standard library. Edit only the file listed in PATHS.

## Checking

Run `python3 tests/check.py` to check the published examples.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1366/G), via codeforces-or-description2code. See `NOTICE.md`.
