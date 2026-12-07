---
family: corpus
slot: codenet-p00378-c
language: c2
corpus_language: c
revision: 1
base: 6f137f23d791e631d5b56c9d83cb10f643112244
base_files_sha256: 0e3d5b9f444dd904408ec8e538b44037d4d956f49d232a934d1e1ff153c6e7ec
cases_sha256: c7fb2d889327f8ca54dca12fcdc56bdf71d0a94b027fc3b3bca6fc4479cef4ef
owned: main.c
licence: CDLA-Permissive-2.0
notice: extra/flash/corpus/c2/codenet-p00378-c.base/NOTICE.md
---
tier: pro
PATHS: main.c
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=c2 source=codenet/p00378 kind=spec-impl

# Heat Strokes (C)

## The task

### Heat Stroke

We have had record hot temperatures this summer. To avoid heat stroke, you decided to buy a quantity of drinking water at the nearby supermarket. Two types of bottled water, 1 and 0.5 liter, are on sale at respective prices there. You have a definite quantity in your mind, but are willing to buy a quantity larger than that if: no combination of these bottles meets the quantity, or, the total price becomes lower.

Given the prices for each bottle of water and the total quantity needed, make a program to seek the lowest price to buy greater than or equal to the quantity required.

### Input

The input is given in the following format.

```
$A$ $B$ $X$
```

The first line provides the prices for a 1-liter bottle $A$ ($1\leq A \leq 1000$), 500-milliliter bottle $B$ ($1 \leq B \leq 1000$), and the total water quantity needed $X$ ($1 \leq X \leq 20000$). All these values are given as integers, and the quantity of water in milliliters.

### Output

Output the total price.

### Sample Input 1

```
180 100 2400
```

### Sample Output 1

```
460
```

### Sample Input 2

```
200 90 2018
```

### Sample Output 2

```
450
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

Adapted from IBM/Project_CodeNet `Project_CodeNet/problem_descriptions/p00378.html` at `Project_Code` (CDLA-Permissive-2.0, Project CodeNet 1.0.0, IBM Research (Puri et al., "CodeNet: A Large-Scale AI for Code Dataset for Learning a Diversity of Coding Tasks", arXiv:2105.12655, 2021), CDLA-Permissive-2.0, https://github.com/IBM/Project_CodeNet. Problem originally from AIZU Online Judge; solutions submitted to that judge by their authors.); see `NOTICE.md`.
