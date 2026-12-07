---
family: corpus
slot: codenet-p00387-go
language: go2
corpus_language: go
revision: 1
base: c8ea2da36103085f6ad8dd9805b463725e39c93e
base_files_sha256: 339bf02b6ea2cbdd451c3d29d452995c4a5bd0f245228cbebece2eb6d11afcdb
cases_sha256: 02138315b9623af04cb9a831440652ad3d12bdc75c827c7cd13ef7f83383c937
owned: main.go
licence: CDLA-Permissive-2.0
notice: extra/flash/corpus/go2/codenet-p00387-go.base/NOTICE.md
---
tier: pro
PATHS: main.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=codenet/p00387 kind=spec-impl

# Party Dress (Go)

## The task

### Party Dress

Yae joins a journey plan, in which parties will be held several times during the itinerary. She wants to participate in all of them and will carry several dresses with her. But the number of dresses she can carry with her may be smaller than that of the party opportunities. In that case, she has to wear some of her dresses more than once.

Fashion-conscious Yae wants to avoid that. At least, she wants to reduce the maximum number of times she has to wear the same dress as far as possible.

Given the number of dresses and frequency of parties, make a program to determine how she can reduce the maximum frequency of wearing the most reused dress.

### Input

The input is given in the following format.

```
$A$ $B$
```

The input line provides the number of dresses $A$ ($1 \leq A \leq 10^5$) and frequency of parties $B$ ($1 \leq B \leq 10^5$).

### Output

Output the frequency she has to wear the most reused dress.

### Sample Input 1

```
3 5
```

### Sample Output 1

```
2
```

### Sample Input 2

```
25 10
```

### Sample Output 2

```
1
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

Adapted from IBM/Project_CodeNet `Project_CodeNet/problem_descriptions/p00387.html` at `Project_Code` (CDLA-Permissive-2.0, Project CodeNet 1.0.0, IBM Research (Puri et al., "CodeNet: A Large-Scale AI for Code Dataset for Learning a Diversity of Coding Tasks", arXiv:2105.12655, 2021), CDLA-Permissive-2.0, https://github.com/IBM/Project_CodeNet. Problem originally from AIZU Online Judge; solutions submitted to that judge by their authors.); see `NOTICE.md`.
