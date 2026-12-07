---
family: corpus
slot: codenet-p00637-js
language: js2
corpus_language: js
revision: 1
base: 998eee2db0d3da931d32cbd8270d818649c2f553
base_files_sha256: fc61b68de932e407665634ebd9d6c76f503471488c0cf91fa1ef139e31db6f2b
cases_sha256: 76ae8074f30d0bc9c999b4571c712bdeeb7182b6027e1c89d909db39294ab199
owned: main.js
licence: CDLA-Permissive-2.0
notice: extra/flash/corpus/js2/codenet-p00637-js.base/NOTICE.md
---
tier: pro
PATHS: main.js
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=js2 source=codenet/p00637 kind=spec-impl

# Citation Format (JavaScript)

## The task

### Problem A: Citation Format

To write a research paper, you should definitely follow the structured format. This format, in many cases, is strictly defined, and students who try to write their papers have a hard time with it.

One of such formats is related to citations. If you refer several pages of a material, you should enumerate their page numbers in ascending order. However, enumerating many page numbers waste space, so you should use the following abbreviated notation:

When you refer all pages between page *a* and page *b* (*a* < *b*), you must use the notation "*a*-*b*". For example, when you refer pages 1, 2, 3, 4, you must write "1-4" not "1 2 3 4". You must not write, for example, "1-2 3-4", "1-3 4", "1-3 2-4" and so on. When you refer one page and do not refer the previous and the next page of that page, you can write just the number of that page, but you must follow the notation when you refer successive pages (more than or equal to 2). Typically, commas are used to separate page numbers, in this problem we use space to separate the page numbers.

You, a kind senior, decided to write a program which generates the abbreviated notation for your junior who struggle with the citation.

### Input

Input consists of several datasets.

The first line of the dataset indicates the number of pages *n*.

Next line consists of *n* integers. These integers are arranged in ascending order and they are differ from each other.

Input ends when *n* = 0.

### Output

For each dataset, output the abbreviated notation in a line. Your program should not print extra space. Especially, be careful about the space at the end of line.

### Constraints

- 1 ≤ *n* ≤ 50

### Sample Input

```
5
1 2 3 5 6
3
7 8 9
0
```

### Output for the Sample Input

```
1-3 5-6
7-9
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

Adapted from IBM/Project_CodeNet `Project_CodeNet/problem_descriptions/p00637.html` at `Project_Code` (CDLA-Permissive-2.0, Project CodeNet 1.0.0, IBM Research (Puri et al., "CodeNet: A Large-Scale AI for Code Dataset for Learning a Diversity of Coding Tasks", arXiv:2105.12655, 2021), CDLA-Permissive-2.0, https://github.com/IBM/Project_CodeNet. Problem originally from AIZU Online Judge; solutions submitted to that judge by their authors.); see `NOTICE.md`.
