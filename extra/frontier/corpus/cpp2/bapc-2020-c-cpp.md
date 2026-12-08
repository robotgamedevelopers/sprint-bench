---
family: corpus
slot: bapc-2020-c-cpp
language: cpp2
corpus_language: cpp
revision: 1
base: 52e25ca8c74f4c18ca96ba2da60bedabcf83f924
base_files_sha256: b48770c2d9c75ed7bbfcf8b0d2d6d5442b20e5ac7ea1d6a61ef61e08231b31b7
cases_sha256: a2d30150d97ca99ec639517d7ddd1843e455f639d10a2a4c00875cf6d723b95d
owned: main.cpp
licence: CC-BY-SA-4.0
notice: extra/frontier/corpus/cpp2/bapc-2020-c-cpp.base/NOTICE.md
---
tier: pro
PATHS: main.cpp
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=cpp2 source=bapc/2020-c kind=spec-impl

# Corrupted Contest (C++)

## The task

*[Figure omitted]*

You are organizing a programming competition in which the rank of a team is first determined by how many problems they have solved. In case of a tie, the team with the lowest time penalty is ranked above the other. However, contrary to the BAPC, the time penalty is equal to $t$ if the *latest* accepted submission was submitted in the $t$th minute, or $0$ if no problem was solved.

For example, if team A solved their first problem in the $5$th minute, their second problem in the $10$th minute and their third problem in the $60$th minute, then their time penalty is $60$. If team B also solved three problems, in the $30$th, $40$th and $50$th minute, their time penalty is $50$ and they would rank above team A.

The contest has finished and you would like to enter the final standings. However, due to a corrupted file you have lost part of the scoreboard. In particular, the column indicating how many problems each team has solved is gone. You do still have the time penalties of all the teams and know that they are in the right order. You also remember how many problems the contest had. You wonder whether, given this information, it is possible to uniquely reconstruct the number of problems that each team has solved.

### Input

The input consists of:

- One line containing two integers: $n$ ($1 \le n \le 10^4$), the number of teams participating, and $p$ ($1 \le p \le 10^4$), the number of contest problems.

- $n$ lines with on line $i$ the time score $t_i$ in minutes ($0 \le t_i \le 10^6$) of the team that is ranked in the $i$th place.

A positive time score of $t$ indicates that a team has submitted their last accepted submission in the $t$th minute. A time score of $0$ indicates that a team hasn't solved any problem.

The input always originates from a valid scoreboard.

### Output

If it is possible to uniquely reconstruct the scores of all the teams,
output $n$ lines containing the number of problems that the $i$th team has solved on the $i$th line.
Otherwise, output "`ambiguous`".

## Interface

Write the whole program in `main.cpp` (C++20 (c++ -std=c++20), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from BAPC `C` at `sha256:74cf4` (CC-BY-SA-4.0, "Corrupted Contest" by Boas Kluiving, BAPC 2020; rights holder: Boas Kluiving; licence CC-BY-SA-4.0 (problem.yaml license: 'cc by-sa')); see `NOTICE.md`.
