# Construct the String (Moo)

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

Write the whole Moo program in `main.moo`. It receives the complete input as one program vararg containing lower-case hexadecimal bytes. Print the answer to standard output. The judge compares whitespace-separated tokens. Use only the standard library. Edit only the file listed in PATHS.

## Checking

Run `python3 tests/check.py` to check the published examples.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1366/G), via codeforces-or-description2code. See `NOTICE.md`.

[Full card](../extra/pro/corpus/moo2/codecontests-1366-g-construct-the-string-moo.md) · [Starter files](../extra/pro/corpus/moo2/codecontests-1366-g-construct-the-string-moo.base/)
