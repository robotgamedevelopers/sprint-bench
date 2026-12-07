---
family: corpus
slot: codenet-p01109-rust
language: rust2
corpus_language: rust
revision: 1
base: 7777f2326eda225d691f8302de7b16a3ded3b998
base_files_sha256: 73434185025c2d8c145336f095765d981bbdde798bd1857b01d880af276b2265
cases_sha256: b8d5e666df81955bda412fe3e9d5770c8cd3a95f6d9a110c9b81bec47969c97d
owned: main.rs
licence: CDLA-Permissive-2.0
notice: extra/reserve/corpus/rust2/codenet-p01109-rust.base/NOTICE.md
---
tier: pro
PATHS: main.rs
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=rust2 source=codenet/p01109 kind=spec-impl

# Income Inequality (Rust)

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

Write the whole program in `main.rs` (Rust 1.98, edition 2021 (rustc, no crates), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 8000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from IBM/Project_CodeNet `Project_CodeNet/problem_descriptions/p01109.html` at `Project_Code` (CDLA-Permissive-2.0, Project CodeNet 1.0.0, IBM Research (Puri et al., "CodeNet: A Large-Scale AI for Code Dataset for Learning a Diversity of Coding Tasks", arXiv:2105.12655, 2021), CDLA-Permissive-2.0, https://github.com/IBM/Project_CodeNet. Problem originally from AIZU Online Judge; solutions submitted to that judge by their authors.); see `NOTICE.md`.
