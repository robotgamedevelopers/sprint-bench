---
family: corpus
slot: codenet-p00777-c
language: c2
corpus_language: c
revision: 1
base: 8120219b97049f05d7a322e7481977f2acc8b064
base_files_sha256: 4ef60a864161d342194f2c86db199c0735b398c0dc1b2172ff2497679f7e2a21
cases_sha256: b7c32c0a2541d8745ca507e939541436bcc89fcad0cbc42fa843b40c697be219
owned: main.c
licence: CDLA-Permissive-2.0
notice: extra/reserve/corpus/c2/codenet-p00777-c.base/NOTICE.md
---
tier: pro
PATHS: main.c
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=c2 source=codenet/p00777 kind=spec-impl

# Bridge Removal (C)

## The task

### Bridge Removal

ICPC islands once had been a popular tourist destination. For nature preservation, however, the government decided to prohibit entrance to the islands, and to remove all the man-made structures there. The hardest part of the project is to remove all the bridges connecting the islands.

There are *n* islands and *n*-1 bridges. The bridges are built so that all the islands are reachable from all the other islands by crossing one or more bridges. The bridge removal team can choose any island as the starting point, and can repeat either of the following steps.

- Move to another island by crossing a bridge that is connected to the current island.
- Remove one bridge that is connected to the current island, and stay at the same island after the removal.

Of course, a bridge, once removed, cannot be crossed in either direction. Crossing or removing a bridge both takes time proportional to the length of the bridge. Your task is to compute the shortest time necessary for removing all the bridges. Note that the island where the team starts can differ from where the team finishes the work.

### Input

The input consists of at most 100 datasets. Each dataset is formatted as follows.

*n*
*p*_{2} *p*_{3} ... *p_{n}*
*d*_{2} *d*_{3} ... *d_{n}*

The first integer *n* (3 ≤ *n* ≤ 800) is the number of the islands. The islands are numbered from 1 to *n*. The second line contains *n*-1 island numbers *p_{i}* (1 ≤ *p_{i}* < *i*), and tells that for each *i* from 2 to *n* the island *i* and the island *p_{i}* are connected by a bridge. The third line contains *n*-1 integers *d_{i}* (1 ≤ *d_{i}* ≤ 100,000) each denoting the length of the corresponding bridge. That is, the length of the bridge connecting the island *i* and *p_{i}* is *d_{i}*. It takes *d_{i}* units of time to cross the bridge, and also the same units of time to remove it. Note that, with this input format, it is assured that all the islands are reachable each other by crossing one or more bridges.

The input ends with a line with a single zero.

### Output

For each dataset, print the minimum time units required to remove all the bridges in a single line. Each line should not have any character other than this number.

### Sample Input

```
4
1 2 3
10 20 30
10
1 2 2 1 5 5 1 8 8
10 1 1 20 1 1 30 1 1
3
1 1
1 1
0
```

### Output for the Sample Input

```
80
136
2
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

Adapted from IBM/Project_CodeNet `Project_CodeNet/problem_descriptions/p00777.html` at `Project_Code` (CDLA-Permissive-2.0, Project CodeNet 1.0.0, IBM Research (Puri et al., "CodeNet: A Large-Scale AI for Code Dataset for Learning a Diversity of Coding Tasks", arXiv:2105.12655, 2021), CDLA-Permissive-2.0, https://github.com/IBM/Project_CodeNet. Problem originally from AIZU Online Judge; solutions submitted to that judge by their authors.); see `NOTICE.md`.
