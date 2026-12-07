---
family: corpus
slot: codenet-p02260-c
language: c2
corpus_language: c
revision: 1
base: 2d42a0ddcc54ef533417e8123b1e3196a1044823
base_files_sha256: 27f8e6d5be046f9932ee4fc8f507fbf90f7c563d36a58d31491b1e1aa92b95e7
cases_sha256: 0b551fcc367b24196f8e9c7ba79106286d3aa1f044892ba912053abc72cbca83
owned: main.c
licence: CDLA-Permissive-2.0
notice: extra/reserve/corpus/c2/codenet-p02260-c.base/NOTICE.md
---
tier: pro
PATHS: main.c
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=c2 source=codenet/p02260 kind=spec-impl

# Selection Sort (C)

## The task

### Selection Sort

Write a program of the Selection Sort algorithm which sorts a sequence A in ascending order. The algorithm should be based on the following pseudocode:

```
SelectionSort(A)
1 for i = 0 to A.length-1
2     mini = i
3     for j = i to A.length-1
4         if A[j] < A[mini]
5             mini = j
6     swap A[i] and A[mini]
```

Note that, indices for array elements are based on 0-origin.

Your program should also print the number of swap operations defined in line 6 of the pseudocode in the case where i ≠ mini.

### Input

The first line of the input includes an integer *N*, the number of elements in the sequence.

In the second line, *N* elements of the sequence are given separated by space characters.

### Output

The output consists of 2 lines.

In the first line, please print the sorted sequence. Two contiguous elements of the sequence should be separated by a space character.

In the second line, please print the number of swap operations.

### Constraints

1 ≤ *N* ≤ 100

### Sample Input 1

```
6
5 6 4 2 1 3
```

### Sample Output 1

```
1 2 3 4 5 6
4
```

### Sample Input 2

```
6
5 2 4 6 1 3
```

### Sample Output 2

```
1 2 3 4 5 6
3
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

Adapted from IBM/Project_CodeNet `Project_CodeNet/problem_descriptions/p02260.html` at `Project_Code` (CDLA-Permissive-2.0, Project CodeNet 1.0.0, IBM Research (Puri et al., "CodeNet: A Large-Scale AI for Code Dataset for Learning a Diversity of Coding Tasks", arXiv:2105.12655, 2021), CDLA-Permissive-2.0, https://github.com/IBM/Project_CodeNet. Problem originally from AIZU Online Judge; solutions submitted to that judge by their authors.); see `NOTICE.md`.
