---
family: corpus
slot: codenet-p00753-c
language: c2
corpus_language: c
revision: 1
base: 5609167e38a4e6d6f0a776d172006bdf4c7360d7
base_files_sha256: 26672d9a28c23588039b50fa882557b5fd70044b1a68629e3cc2c05769af555f
cases_sha256: 6f891d8b32c2ddb6ee6b0b87cf3d5e50cec0b5aa1cbcc63017c8a33ba8d234ed
owned: main.c
licence: CDLA-Permissive-2.0
notice: extra/flash/corpus/c2/codenet-p00753-c.base/NOTICE.md
---
tier: pro
PATHS: main.c
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=c2 source=codenet/p00753 kind=spec-impl

# Chebyshev's Theorem (C)

## The task

### Chebyshev's Theorem

If *n* is a positive integer, there exists at least one prime number greater than *n* and less than or equal to 2*n*. This fact is known as Chebyshev's theorem or the Bertrand-Chebyshev theorem, which had been conjectured by Joseph Louis François Bertrand (1822–1900) and was proven by Pafnuty Lvovich Chebyshev (Пафнутий Львович Чебышёв, 1821–1894) in 1850. Srinivasa Aiyangar Ramanujan (1887–1920) gave an elementary proof in his paper published in 1919. Paul Erdős (1913–1996) discovered another elementary proof in 1932.

For example, there exist 4 prime numbers greater than 10 and less than or equal to 20, i.e. 11, 13, 17 and 19. There exist 3 prime numbers greater than 14 and less than or equal to 28, i.e. 17, 19 and 23.

Your mission is to write a program that counts the prime numbers greater than *n* and less than or equal to 2*n* for each given positive integer *n*. Using such a program, you can verify Chebyshev's theorem for individual positive integers.

### Input

The input is a sequence of datasets. A dataset is a line containing a single positive integer *n*. You may assume *n* ≤ 123456.

The end of the input is indicated by a line containing a single zero. It is not a dataset.

### Output

The output should be composed of as many lines as the input datasets. Each line should contain a single integer and should never contain extra characters.

The output integer corresponding to a dataset consisting of an integer *n* should be the number of the prime numbers *p* satisfying *n* < *p* ≤ 2*n*.

### Sample Input

```
1
10
13
100
1000
10000
100000
0
```

### Output for the Sample Input

```
1
4
3
21
135
1033
8392
```

## Interface

Write the whole program in `main.c` (C11 (cc -std=c11), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 8000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from IBM/Project_CodeNet `Project_CodeNet/problem_descriptions/p00753.html` at `Project_Code` (CDLA-Permissive-2.0, Project CodeNet 1.0.0, IBM Research (Puri et al., "CodeNet: A Large-Scale AI for Code Dataset for Learning a Diversity of Coding Tasks", arXiv:2105.12655, 2021), CDLA-Permissive-2.0, https://github.com/IBM/Project_CodeNet. Problem originally from AIZU Online Judge; solutions submitted to that judge by their authors.); see `NOTICE.md`.
