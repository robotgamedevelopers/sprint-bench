---
family: corpus
slot: bapc-2022-bellevue-go
language: go2
corpus_language: go
revision: 1
base: 8a156d63b2cdb09eb67a0e05039051ca94714503
base_files_sha256: bf76499ae822c421112182f91b7be4c07b2ff205884aceee057c2707e04167d1
cases_sha256: 8f51e68445d5ebe6bdcf5d5f7bab46ca323a757256984417e76ebabd345fffa5
owned: main.go
licence: CC-BY-SA-4.0
notice: incoming/corpus/go2/bapc-2022-bellevue-go.base/NOTICE.md
---
tier: pro
PATHS: main.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=bapc/2022-bellevue kind=spec-impl

# Bellevue (Go)

## The task

*[Figure omitted: Sunset over the Mediterranean sea. CC0 by Ragnar Groot Koerkamp]*

As any photographer knows, any good sunset photo has the sun setting over the sea.
In fact, the more sea that is visible in the photo, the prettier it is!

You are currently visiting the island Bellevue, and you would like to take a photo of
either the sunrise to the east or the sunset to the west
to submit it to Bellevue's Astonishing Photography Competition.
By carefully studying the topographic maps, you managed to find the east-west
profile of the island. Now you would like to know the maximal amount of sea that
you could capture in a photo, measured as the viewing angle covered by water.

The profile of the island is given as a piecewise linear function consisting of
$n-1$ segments between $n$ points.
The island starts and ends at sea level.
As an example, Figure \ref{fig:profile} shows the profile of the first sample case.

Note that the viewing angle of your lens is not large enough to capture the
ocean to the east and west of the island in one shot.
Also, the viewing angle of sea at sea level is $0$ degrees.

*[Figure omitted: The east-west profile of the island in the first sample case.]*

### Input

The input consists of:

- One line with an integer $n$ ($3\leq n\leq 50\,000$),
the number of points.

- $n$ lines with two integers $x_i$ and $y_i$ ($0\leq x_i, y_i \leq 50\,000$),
a point in the east-west profile of the island.

It is guaranteed that the points are given from left to right ($x_1<x_2<\dots<x_n$)
and that the island starts and ends at sea level ($y_1 = y_n = 0$).
The interior of the island is all above sea level ($y_i > 0$ for $1<i<n$).

### Output

Output the maximal viewing angle of sea you can see, in degrees.

Your answer should have an absolute or relative error of at most $10^{-6}$.

## Interface

Write the whole program in `main.go` (Go 1.26, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens; numbers within 1e-06 (absolute or relative) are equal.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from BAPC `bellevue` at `sha256:6c6f4` (CC-BY-SA-4.0, "Bellevue" by Ragnar Groot Koerkamp, BAPC 2022; rights holder: Ragnar Groot Koerkamp; licence CC-BY-SA-4.0 (problem.yaml license: 'cc by-sa')); see `NOTICE.md`.
