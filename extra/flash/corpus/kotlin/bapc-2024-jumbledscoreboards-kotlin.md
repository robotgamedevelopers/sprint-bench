---
family: corpus
slot: bapc-2024-jumbledscoreboards-kotlin
language: kotlin
corpus_language: kotlin
revision: 1
base: 6b87ebb4f2d47e441835435238b3a3987c086552
base_files_sha256: 662c654a756f48543f1ca8a8231822e01744d486f8c064d1dd953bf328b4a196
cases_sha256: ee1701abe8ba63ef14f739f1e17b0a665c81e118854340a4e15eda37cf42792f
owned: main.kt
licence: CC-BY-SA-4.0
notice: extra/flash/corpus/kotlin/bapc-2024-jumbledscoreboards-kotlin.base/NOTICE.md
---
tier: pro
PATHS: main.kt
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=kotlin source=bapc/2024-jumbledscoreboards kind=spec-impl

# Jumbled Scoreboards (Kotlin)

## The task

*[Figure omitted: One of the pictures that you received for the first sample input.
CC BY 2.0 by Adam Baker on [Flickr](https://www.flickr.com/photos/atbaker/288807033/), modified]*

You were so hyped to attend the final game of the Ball And Paddle Competition,
where the two best teams in the world compete to paddle as many balls into the opponent's goal as possible.
But alas, you fell ill, and cannot join your friends.
Luckily, your friends took lots of pictures during the match,
and after the match concluded, they sent you all the pictures that they have.
Because the messaging app uploads and downloads the pictures in parallel,
you are wondering whether you received them in chronological order.
It looks like the scoreboards in each picture are unique,
and knowing that the score of a team can only increase over time,
you should be able to figure this out.
Feeling too sick to check the order of the pictures manually,
you decide to write a program that checks temporal consistency based on the scoreboards that are in the picture.

Given a list of intermediate scores from the match,
determine whether the scores are in chronological order.

### Input

The input consists of:

- One line with an integer $n$ ($1\leq n\leq 100$), the number of pictures you received.

- $n$ lines, each with two integers $a$ and $b$ ($0 \leq a,b \leq 100$),
the scores of the two teams in one of the pictures.

Every pair of scores $(a, b)$ in the input is unique.

The order of the scores in the input is the order in which you received the pictures.

### Output

Output "`yes`" if the scores are in chronological order, or "`no`" if they are not.

## Interface

Write the whole program in `main.kt` (Kotlin 2.4 (JVM 21), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens, ignoring letter case.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from BAPC `jumbledscoreboards` at `sha256:87dad` (CC-BY-SA-4.0, "Jumbled Scoreboards" by Lammert Westerdijk, BAPC 2024; rights holder: Lammert Westerdijk; licence CC-BY-SA-4.0 (problem.yaml license: 'cc by-sa')); see `NOTICE.md`.
