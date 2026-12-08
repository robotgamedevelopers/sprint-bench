---
family: corpus
slot: bapc-2021-lopsidedlineup-cpp
language: cpp2
corpus_language: cpp
revision: 1
base: ddfe81ce84147f445c471130c11e3a2de07f978e
base_files_sha256: 317ae351ca9cfe582608cdd650639d5b66704c2722ce17013ec21954c90504df
cases_sha256: b72fec3d7d0264a117e6a22d620673ed9eeed81f2cfdff1dc02a840cace9078c
owned: main.cpp
licence: CC-BY-SA-4.0
notice: extra/flash/corpus/cpp2/bapc-2021-lopsidedlineup-cpp.base/NOTICE.md
---
tier: pro
PATHS: main.cpp
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=cpp2 source=bapc/2021-lopsidedlineup kind=spec-impl

# Lopsided Lineup (C++)

## The task

*[Figure omitted: Unbalanced scales
(from WikiMedia Commons)]*

Together with your coworker, Sergey, you are organizing the exciting Billiards and Pool Competition for your coworkers in your small company. However, communication has not been great between you two. You are not sure you and Sergey think alike, but as far as you are concerned, this would be a great opportunity to do some team building. The actual prizes are meaningless, but there is possibly a lot to be gained from this in team bonding. You want to maximise result.

You start reading some pseudo-scientific books on team management, and after some research, you conclude that there are two good ways of team bonding: people feel more connected after either a triumphant victory or a crushing defeat. This gives you a great idea: if you divide your coworkers into two groups that are as far apart in skill level as possible, both teams will experience improved bonding! You therefore think it is optimal to try to make the teams as unbalanced as possible. Make sure, however, that the teams are of equal size.

With a bit of work you come up with a nice model for the strength of a team. You
think team strength is mainly determined by how well two players play together,
whether they encourage one another and complement each other's weaknesses.
Whenever two players $i$ and $j$ are in the same team, they increase the team
score by an integer $c_{i,j}$.
The total score of a team is thus equal to the sum of $c_{i,j}$, over all
unordered pairs of players $i$ and $j$ in the team.

### Input

The input consists of:

- One line with an even integer $n$ ($2\leq n\leq 1000$), the total
number of players.

- $n$ lines, the $i$th of which contains $n$ integers
$c_{i,1}, c_{i,2}, \dots, c_{i, n}$ ($-10^6 \leq c_{i,j} \leq 10^6$).

For any $i$ and $j$, it is guaranteed that $c_{i,i} = 0$ and $c_{i,j} = c_{j,i}$.

### Output

Output the maximum possible difference in strength between two teams of
equal size.

## Interface

Write the whole program in `main.cpp` (C++20 (c++ -std=c++20), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens, ignoring letter case.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from BAPC `lopsidedlineup` at `sha256:b888c` (CC-BY-SA-4.0, "Lopsided Lineup" by Jorke de Vlas, BAPC 2021; rights holder: Jorke de Vlas; licence CC-BY-SA-4.0 (problem.yaml license: 'cc by-sa')); see `NOTICE.md`.
