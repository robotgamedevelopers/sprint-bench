---
family: corpus
slot: codenet-p00603-csharp
language: csharp2
corpus_language: csharp
revision: 1
base: 7d9fcf7801f26e401cbee849f0561db8c1ee53d3
base_files_sha256: a48c76dfc007e2c38db4cbc40bb6c18a0ecd23240245caa0049f1ae5cf5e05a8
cases_sha256: 70477a38265d8be44e4fa5a3ac9d986b5b519dd55edc5808c0ce31476b7a226f
owned: Program.cs
licence: CDLA-Permissive-2.0
notice: extra/reserve/corpus/csharp2/codenet-p00603-csharp.base/NOTICE.md
---
tier: pro
PATHS: Program.cs
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=csharp2 source=codenet/p00603 kind=spec-impl

# Riffle Shuffle (C#)

## The task

### Problem I: Riffle Shuffle

There are a number of ways to shuffle a deck of cards. Riffle shuffle is one such example. The following is how to perform riffle shuffle.

There is a deck of *n* cards. First, we divide it into two decks; deck A which consists of the top half of it and deck B of the bottom half. Deck A will have one more card when *n* is odd.

Next, *c* cards are pulled from bottom of deck A and are stacked on deck C, which is empty initially. Then *c* cards are pulled from bottom of deck B and stacked on deck C, likewise. This operation is repeated until deck A and B become empty. When the number of cards of deck A(B) is less than *c*, all cards are pulled. Finally we obtain shuffled deck C. See an example below:

```
  - A single riffle operation where n = 9, c = 3

    for given deck [0 1 2 3 4 5 6 7 8]  (right is top)

    - Step 0
    deck A [4 5 6 7 8]
    deck B [0 1 2 3]
    deck C []

    - Step 1
    deck A [7 8]
    deck B [0 1 2 3]
    deck C [4 5 6]

    - Step 2
    deck A [7 8]
    deck B [3]
    deck C [4 5 6 0 1 2]

    - Step 3
    deck A []
    deck B [3]
    deck C [4 5 6 0 1 2 7 8]

    - Step 4
    deck A []
    deck B []
    deck C [4 5 6 0 1 2 7 8 3]

    shuffled deck [4 5 6 0 1 2 7 8 3]
```

This operation, called riffle operation, is repeated several times.

Write a program that simulates Riffle shuffle and answer which card will be finally placed on the top of the deck.

### Input

The input consists of multiple data sets. Each data set starts with a line containing two positive integers *n*(1 ≤ *n* ≤ 50) and *r*(1 ≤ *r* ≤ 50); *n* and *r* are the number of cards in the deck and the number of riffle operations, respectively.

*r* more positive integers follow, each of which represents a riffle operation. These riffle operations are performed in the listed order. Each integer represents *c*, which is explained above.

The end of the input is indicated by EOF. The number of data sets is less than 100.

### Output

For each data set in the input, your program should print the number of the top card after the shuffle. Assume that at the beginning the cards are numbered from 0 to *n*-1, from the bottom to the top. Each number should be written in a sparate line without any superfluous characters such as leading or following spaces.

### Sample Input

```
9 1
3
9 4
1 2 3 4
```

### Output for the Sample Input

```
3
0
```

## Interface

Write the whole program in `Program.cs` (C# (.NET SDK 10, console app, no packages), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from IBM/Project_CodeNet `Project_CodeNet/problem_descriptions/p00603.html` at `Project_Code` (CDLA-Permissive-2.0, Project CodeNet 1.0.0, IBM Research (Puri et al., "CodeNet: A Large-Scale AI for Code Dataset for Learning a Diversity of Coding Tasks", arXiv:2105.12655, 2021), CDLA-Permissive-2.0, https://github.com/IBM/Project_CodeNet. Problem originally from AIZU Online Judge; solutions submitted to that judge by their authors.); see `NOTICE.md`.
