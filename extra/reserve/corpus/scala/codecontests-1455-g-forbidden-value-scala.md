---
family: corpus
slot: codecontests-1455-g-forbidden-value-scala
language: scala
corpus_language: scala
revision: 1
base: cf4011079aeb12182edcb54f0450334a658a7083
base_files_sha256: 2f19f63433e05915eccfc670e033332d9e815e1d8780511d8e3e70302fb41b18
cases_sha256: 24a8f1336a13fe3ebd0af8d0a5dc0120a6c86b125a50abcc073252646b3c7f6c
owned: main.scala
licence: CC-BY-4.0
notice: extra/reserve/corpus/scala/codecontests-1455-g-forbidden-value-scala.base/NOTICE.md
---
tier: pro
PATHS: main.scala
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=scala source=codecontests/1455-g-forbidden-value kind=spec-impl

# Forbidden Value (Scala)

## The task

Polycarp is editing a complicated computer program. First, variable x is declared and assigned to 0. Then there are instructions of two types: 

  1. set y v — assign x a value y or spend v burles to remove that instruction (thus, not reassign x); 
  2. if y ... end block — execute instructions inside the if block if the value of x is y and ignore the block otherwise. 



if blocks can contain set instructions and other if blocks inside them.

However, when the value of x gets assigned to s, the computer breaks and immediately catches fire. Polycarp wants to prevent that from happening and spend as few burles as possible.

What is the minimum amount of burles he can spend on removing set instructions to never assign x to s?

Input

The first line contains two integers n and s (1 ≤ n ≤ 2 ⋅ 10^5, 1 ≤ s ≤ 2 ⋅ 10^5) — the number of lines in the program and the forbidden value of x.

The following n lines describe the program. Each line is one of three types: 

  1. set y v (0 ≤ y ≤ 2 ⋅ 10^5, 1 ≤ v ≤ 10^9); 
  2. if y (0 ≤ y ≤ 2 ⋅ 10^5); 
  3. end. 



Each if instruction is matched by an end instruction. Each end instruction has an if instruction to match.

Output

Print a single integer — the minimum amount of burles Polycarp can spend on removing set instructions to never assign x to s.

Examples

Input


5 1
set 1 10
set 2 15
if 2
set 1 7
end


Output


17


Input


7 2
set 3 4
if 3
set 10 4
set 2 7
set 10 1
end
set 4 2


Output


4


Input


9 200
if 0
set 5 5
if 5
set 100 13
end
if 100
set 200 1
end
end


Output


1


Input


1 10
set 1 15


Output


0

## Interface

Write the whole program in `main.scala` (Scala 3.10 (scala-cli 1.19, offline), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1455_G. Forbidden Value` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1455/G), via codeforces-or-description2code.); see `NOTICE.md`.
