---
family: corpus
slot: codenet-p00357-js
language: js2
corpus_language: js
revision: 1
base: 72aceb48a2e646b2d03cd836f5a683a66ef01349
base_files_sha256: 74ee8f81d8e96ab132720636c85522bdefa769685de86e0223a583ac4dc6eb51
cases_sha256: 37b65dbfdea560b4229013e5e94ed080ec74fd545f93517ae8f56cb8172681d8
owned: main.js
licence: CDLA-Permissive-2.0
notice: extra/flash/corpus/js2/codenet-p00357-js.base/NOTICE.md
---
tier: pro
PATHS: main.js
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=js2 source=codenet/p00357 kind=spec-impl

# Trampoline (JavaScript)

## The task

### Trampoline

A plurality of trampolines are arranged in a line at 10 m intervals. Each trampoline has its own maximum horizontal distance within which the jumper can jump safely. Starting from the left-most trampoline, the jumper jumps to another trampoline within the allowed jumping range. The jumper wants to repeat jumping until he/she reaches the right-most trampoline, and then tries to return to the left-most trampoline only through jumping. Can the jumper complete the roundtrip without a single stepping-down from a trampoline?

Write a program to report if the jumper can complete the journey using the list of maximum horizontal reaches of these trampolines. Assume that the trampolines are points without spatial extent.

### Input

The input is given in the following format.

```
N
d_1
d_2
:
d_N
```

The first line provides the number of trampolines $N$ (2 ≤ $N$ ≤ 3 × 10^{5}). Each of the subsequent $N$ lines gives the maximum allowable jumping distance in integer meters for the $i$-th trampoline $d_i$ (1 ≤ $d_i$ ≤ 10^{6}).

### Output

Output "yes" if the jumper can complete the roundtrip, or "no" if he/she cannot.

### Sample Input 1

```
4
20
5
10
1
```

### Sample Output 1

```
no
```

### Sample Input 2

```
3
10
5
10
```

### Sample Output 2

```
no
```

### Sample Input 3

```
4
20
30
1
20
```

### Sample Output 3

```
yes
```

## Interface

Write the whole program in `main.js` (JavaScript (Node 26, CommonJS, no packages), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) runs your program on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from IBM/Project_CodeNet `Project_CodeNet/problem_descriptions/p00357.html` at `Project_Code` (CDLA-Permissive-2.0, Project CodeNet 1.0.0, IBM Research (Puri et al., "CodeNet: A Large-Scale AI for Code Dataset for Learning a Diversity of Coding Tasks", arXiv:2105.12655, 2021), CDLA-Permissive-2.0, https://github.com/IBM/Project_CodeNet. Problem originally from AIZU Online Judge; solutions submitted to that judge by their authors.); see `NOTICE.md`.
