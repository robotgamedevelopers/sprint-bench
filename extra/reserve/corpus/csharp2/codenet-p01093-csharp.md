---
family: corpus
slot: codenet-p01093-csharp
language: csharp2
corpus_language: csharp
revision: 1
base: a9bf5c99ef8988cff1f554c6eb76dd7cd21ebd51
base_files_sha256: a825e1d952f103d2d393aa84eb016515507de55e8dd3bb18f759ff516a4c8d40
cases_sha256: 2b1025a18c584844395e6ffc29156511a9245bd98ac734649a4c86d3d2e0635e
owned: Program.cs
licence: CDLA-Permissive-2.0
notice: extra/reserve/corpus/csharp2/codenet-p01093-csharp.base/NOTICE.md
---
tier: pro
PATHS: Program.cs
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=csharp2 source=codenet/p01093 kind=spec-impl

# Selection of Participants of an Experiment (C#)

## The task

### Selection of Participants of an Experiment

Dr. Tsukuba has devised a new method of programming training. In order to evaluate the effectiveness of this method, he plans to carry out a control experiment. Having two students as the participants of the experiment, one of them will be trained under the conventional method and the other under his new method. Comparing the final scores of these two, he will be able to judge the effectiveness of his method.

It is important to select two students having the closest possible scores, for making the comparison fair. He has a list of the scores of all students who can participate in the experiment. You are asked to write a program which selects two of them having the smallest difference in their scores.

### Input

The input consists of multiple datasets, each in the following format.

*n*
*a*_{1} *a*_{2} … *a_{n}*

A dataset consists of two lines. The number of students *n* is given in the first line. *n* is an integer satisfying 2 ≤ *n* ≤ 1000. The second line gives scores of *n* students. *a_{i}* (1 ≤ *i* ≤ *n*) is the score of the *i*-th student, which is a non-negative integer not greater than 1,000,000.

The end of the input is indicated by a line containing a zero. The sum of *n*'s of all the datasets does not exceed 50,000.

### Output

For each dataset, select two students with the smallest difference in their scores, and output in a line (the absolute value of) the difference.

### Sample Input

```
5
10 10 10 10 10
5
1 5 8 9 11
7
11 34 83 47 59 29 70
0
```

### Output for the Sample Input

```
0
1
5
```

## Interface

Write the whole program in `Program.cs` (C# (.NET SDK 10, console app, no packages), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 8000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from IBM/Project_CodeNet `Project_CodeNet/problem_descriptions/p01093.html` at `Project_Code` (CDLA-Permissive-2.0, Project CodeNet 1.0.0, IBM Research (Puri et al., "CodeNet: A Large-Scale AI for Code Dataset for Learning a Diversity of Coding Tasks", arXiv:2105.12655, 2021), CDLA-Permissive-2.0, https://github.com/IBM/Project_CodeNet. Problem originally from AIZU Online Judge; solutions submitted to that judge by their authors.); see `NOTICE.md`.
