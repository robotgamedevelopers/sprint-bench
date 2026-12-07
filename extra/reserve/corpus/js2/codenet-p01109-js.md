---
family: corpus
slot: codenet-p01109-js
language: js2
corpus_language: js
revision: 1
base: d880e2d8f10e0ec49afd9d78ab0ea78fa7b3c1cc
base_files_sha256: 821aaa0b89472b3823394a8caa78c53f60d40997996444334bc62365b8131903
cases_sha256: 3d4ea8ae8888aea882ea299f1626343c3063aae8bc7ddc6b881ce6c81c4ff5dc
owned: main.js
licence: CDLA-Permissive-2.0
notice: extra/reserve/corpus/js2/codenet-p01109-js.base/NOTICE.md
---
tier: pro
PATHS: main.js
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=js2 source=codenet/p01109 kind=spec-impl

# Income Inequality (JavaScript)

## The task

### Income Inequality

We often compute the average as the first step in processing statistical data. Yes, the average is a good tendency measure of data, but it is not always the best. In some cases, the average may hinder the understanding of the data.

For example, consider the national income of a country. As the term *income inequality* suggests, a small number of people earn a good portion of the gross national income in many countries. In such cases, the average income computes much higher than the income of the vast majority. It is not appropriate to regard the average as the income of typical people.

Let us observe the above-mentioned phenomenon in some concrete data. Incomes of *n* people, *a*_{1}, ... , *a_{n}*, are given. You are asked to write a program that reports the number of people whose incomes are less than or equal to the average (*a*_{1} + ... + *a_{n}*) / *n*.

### Input

The input consists of multiple datasets, each in the following format.

*n*
*a*_{1} *a*_{2} ... *a_{n}*

A dataset consists of two lines. In the first line, the number of people *n* is given. *n* is an integer satisfying 2 ≤ *n* ≤ 10 000. In the second line, incomes of *n* people are given. *a_{i}* (1 ≤ *i* ≤ *n*) is the income of the *i*-th person. This value is an integer greater than or equal to 1 and less than or equal to 100 000.

The end of the input is indicated by a line containing a zero. The sum of *n*'s of all the datasets does not exceed 50 000.

### Output

For each dataset, output the number of people whose incomes are less than or equal to the average.

### Sample Input

```
7
15 15 15 15 15 15 15
4
10 20 30 60
10
1 1 1 1 1 1 1 1 1 100
7
90 90 90 90 90 90 10
7
2 7 1 8 2 8 4
0
```

### Output for the Sample Input

```
7
3
9
1
4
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

Adapted from IBM/Project_CodeNet `Project_CodeNet/problem_descriptions/p01109.html` at `Project_Code` (CDLA-Permissive-2.0, Project CodeNet 1.0.0, IBM Research (Puri et al., "CodeNet: A Large-Scale AI for Code Dataset for Learning a Diversity of Coding Tasks", arXiv:2105.12655, 2021), CDLA-Permissive-2.0, https://github.com/IBM/Project_CodeNet. Problem originally from AIZU Online Judge; solutions submitted to that judge by their authors.); see `NOTICE.md`.
