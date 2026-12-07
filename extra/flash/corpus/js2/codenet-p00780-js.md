---
family: corpus
slot: codenet-p00780-js
language: js2
corpus_language: js
revision: 1
base: deda57b08879978cb92948cd1d138bf16df32ad5
base_files_sha256: 92890eb60480e17367343dcec25ba3bd81e0c1b7218add0b4ba49059472607dd
cases_sha256: 64db42e4b1f8bc3cfca1a3a941aba5986362d280ad269fa31bc2d829e257aa28
owned: main.js
licence: CDLA-Permissive-2.0
notice: extra/flash/corpus/js2/codenet-p00780-js.base/NOTICE.md
---
tier: pro
PATHS: main.js
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=js2 source=codenet/p00780 kind=spec-impl

# Goldbach's Conjecture (JavaScript)

## The task

### Problem A:Goldbach's Conjecture

**Goldbach's Conjecture:** For any even number *n* greater than or equal to 4, there exists at least one pair of prime numbers *p*_{1} and *p*_{2} such that *n* = *p*_{1} + *p*_{2}.

This conjecture has not been proved nor refused yet. No one is sure whether this conjecture actually holds. However, one can find such a pair of prime numbers, if any, for a given even number. The problem here is to write a program that reports the number of all the pairs of prime numbers satisfying the condition in the conjecture for a given even number.

A sequence of even numbers is given as input. Corresponding to each number, the program should output the number of pairs mentioned above. Notice that we are intereseted in the number of essentially different pairs and therefore you should not count (*p*_{1}, *p*_{2}) and (*p*_{2}, *p*_{1}) separately as two different pairs.

### Input

An integer is given in each input line. You may assume that each integer is even, and is greater than or equal to 4 and less than 2^{15}. The end of the input is indicated by a number 0.

### Output

Each output line should contain an integer number. No other characters should appear in the output.

### Sample Input

```
6
10
12
0
```

### Output for the Sample Input

```
1
2
1
```

## Interface

Write the whole program in `main.js` (JavaScript (Node 26, CommonJS, no packages), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 8000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) runs your program on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from IBM/Project_CodeNet `Project_CodeNet/problem_descriptions/p00780.html` at `Project_Code` (CDLA-Permissive-2.0, Project CodeNet 1.0.0, IBM Research (Puri et al., "CodeNet: A Large-Scale AI for Code Dataset for Learning a Diversity of Coding Tasks", arXiv:2105.12655, 2021), CDLA-Permissive-2.0, https://github.com/IBM/Project_CodeNet. Problem originally from AIZU Online Judge; solutions submitted to that judge by their authors.); see `NOTICE.md`.
