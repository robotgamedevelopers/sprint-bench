---
family: corpus
slot: codenet-p00018-go
language: go2
corpus_language: go
revision: 1
base: 29d237db945f5c2e46ea81d672b689b700c6a5b6
base_files_sha256: d56cebb13faee84db36f96babd3737a5ca32d86992a5ddf99e6e91a43c5bb3ab
cases_sha256: dbded751ac5381e3e75a7ef95ae598c15ffcd782f23e0d7e6cd880ab52e7f1e1
owned: main.go
licence: CDLA-Permissive-2.0
notice: extra/flash/corpus/go2/codenet-p00018-go.base/NOTICE.md
---
tier: pro
PATHS: main.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=codenet/p00018 kind=spec-impl

# Sorting Five Numbers (Go)

## The task

### Sorting Five Numbers

Write a program which reads five numbers and sorts them in descending order.

### Input

Input consists of five numbers $a$, $b$, $c$, $d$ and $e$ (-100000 ≤ $a$, $b$, $c$, $d$,$e$ ≤ 100000). The five numbers are separeted by a space.

### Output

Print the ordered numbers in a line. Adjacent numbers should be separated by a space.

### Sample Input

```
3 6 9 7 5
```

### Output for the Sample Input

```
9 7 6 5 3
```

## Interface

Write the whole program in `main.go` (Go 1.26, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from IBM/Project_CodeNet `Project_CodeNet/problem_descriptions/p00018.html` at `Project_Code` (CDLA-Permissive-2.0, Project CodeNet 1.0.0, IBM Research (Puri et al., "CodeNet: A Large-Scale AI for Code Dataset for Learning a Diversity of Coding Tasks", arXiv:2105.12655, 2021), CDLA-Permissive-2.0, https://github.com/IBM/Project_CodeNet. Problem originally from AIZU Online Judge; solutions submitted to that judge by their authors.); see `NOTICE.md`.
