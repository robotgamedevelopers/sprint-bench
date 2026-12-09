---
family: corpus
slot: bapc-2023-examstudyplanning-cpp
language: cpp2
corpus_language: cpp
revision: 1
base: d30f67043d924a5c8a4395485684e586c22dbc8d
base_files_sha256: cba0d3cf0c4cf95668fc7de21e288af2bdb7a7cc31c47a7e22c153dab252869a
cases_sha256: c85789b4dc580590802bee04085a3ae9f81ef3cbb83d8a2f4605739641d50c93
owned: main.cpp
licence: CC-BY-SA-4.0
notice: extra/flash/corpus/cpp2/bapc-2023-examstudyplanning-cpp.base/NOTICE.md
---
tier: pro
PATHS: main.cpp
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=cpp2 source=bapc/2023-examstudyplanning kind=spec-impl

# Exam Study Planning (C++)

## The task

*[Figure omitted: Pixabay Content License by
Andrew Tan on [Pixabay](https://pixabay.com/photos/library-la-trobe-study-students-1400313/)]*

You have *a lot* of exams today! And you have not yet prepared for any of them!
At least you know from experience that if you study enough for an exam, you
will for sure pass it quickly, well within the allotted time. Even better, you stared so long
at the daunting course curricula that you now know exactly how much time you will
need to study for each exam in order to pass it within the given time. If
you do not study long enough, you will for sure fail it.

As it happens, your university has some weird bureaucratic rules that require you
to attend *all* your exams. The horror! And leaving early is not allowed,
unless you know for sure you passed it!

Given the full exam schedule of when each exam starts, how long each exam
takes, how much time you need to study for each exam, and how quickly you can
finish each exam you studied for, how many exams can you pass at most?

You may start studying at time $0$, but can only study while not making an exam.
The preparation for an exam does not have to be done in a contiguous block of
time and may be interrupted.

### Input

The input consists of:

- One line with an integer \(n\) (\(1 \leq n\leq 2000\)), the number of exams you have to attend.

- \(n\) lines, the \(i\)th of which contains four integers describing an exam:

- \(s_i\) (\(0 \leq s_i\)), the start time of the \(i\)th exam,

- \(p_i\) (\(s_i < p_i\)), the end time of the \(i\)th exam if you prepare for it,

- \(e_i\) (\(p_i \leq e_i \leq 10^9\)), the end time of the \(i\)th exam if you do not prepare for it,

- \(a_i\) (\(1 \leq a_i \leq 10^9\)), the time needed to prepare the \(i\)th exam.

The exams are given in ascending order of start time, and do not overlap, i.e. \(e_i \leq s_{i+1}\) holds for \(1 \leq i < n\).

### Output

Output the maximum number of exams you can pass.

## Interface

Write the whole program in `main.cpp` (C++20 (c++ -std=c++20), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from BAPC `examstudyplanning` at `sha256:6387d` (CC-BY-SA-4.0, "Exam Study Planning" by Jorke de Vlas and Reinier Schmiermann, BAPC 2023; rights holder: Jorke de Vlas and Reinier Schmiermann; licence CC-BY-SA-4.0 (problem.yaml license: 'cc by-sa')); see `NOTICE.md`.
