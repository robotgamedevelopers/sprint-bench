---
family: corpus
slot: codecontests-1366-g-construct-the-string-scala
language: scala
corpus_language: scala
revision: 1
base: 0bceb55714dbf2b99c2c5780bc825cb5716588f7
base_files_sha256: 5da4a74088415865e1006b3ab233d326839a1eec4c6f3224b50360836bee3322
cases_sha256: 548333e8e48e4c6a6cb8bc917b525769fb5bf87d6f86523c35c982a7be35897f
owned: main.scala
licence: CC-BY-4.0
notice: extra/reserve/corpus/scala/codecontests-1366-g-construct-the-string-scala.base/NOTICE.md
---
tier: pro
PATHS: main.scala
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=scala source=codecontests/1366-g-construct-the-string kind=spec-impl

# Construct the String (Scala)

## The task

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

Write the whole program in `main.scala` (Scala 3.10 (scala-cli 1.19, offline), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 4000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1366_G. Construct the String` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1366/G), via codeforces-or-description2code.); see `NOTICE.md`.
