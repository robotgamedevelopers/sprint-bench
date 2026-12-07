---
family: corpus
slot: codenet-p00590-c
language: c2
corpus_language: c
revision: 1
base: 20d1f9824ec80d1bf71ba21fc96a4b8f51ca8eb1
base_files_sha256: b863b7caa27d3b2f00e958279a97387c1de9c50141812476f75f64e123a1c533
cases_sha256: a74e6213421118dd318c9cfcccaeba56df7039a969040b21bab7318a6bbfb6a8
owned: main.c
licence: CDLA-Permissive-2.0
notice: extra/flash/corpus/c2/codenet-p00590-c.base/NOTICE.md
---
tier: pro
PATHS: main.c
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=c2 source=codenet/p00590 kind=spec-impl

# Pair of Primes (C)

## The task

### Pair of Primes

We arrange the numbers between 1 and N (1 <= N <= 10000) in increasing order and decreasing order like this:

```
1 2 3 4 5 6 7 8 9 . . . N
N . . . 9 8 7 6 5 4 3 2 1
```

Two numbers faced each other form a pair. Your task is to compute the number of pairs P such that both numbers in the pairs are prime.

### Input

Input contains several test cases. Each test case consists of an integer N in one line.

### Output

For each line of input, output P .

### Sample Input

```
1
4
7
51
```

### Output for the Sample Input

```
0
2
2
6
```

## Interface

Write the whole program in `main.c` (C11 (cc -std=c11), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from IBM/Project_CodeNet `Project_CodeNet/problem_descriptions/p00590.html` at `Project_Code` (CDLA-Permissive-2.0, Project CodeNet 1.0.0, IBM Research (Puri et al., "CodeNet: A Large-Scale AI for Code Dataset for Learning a Diversity of Coding Tasks", arXiv:2105.12655, 2021), CDLA-Permissive-2.0, https://github.com/IBM/Project_CodeNet. Problem originally from AIZU Online Judge; solutions submitted to that judge by their authors.); see `NOTICE.md`.
