---
family: corpus
slot: codenet-p01094-csharp
language: csharp2
corpus_language: csharp
revision: 1
base: 13abd9bb3bec9b1a2061724181a9cb4d8ac7c2c7
base_files_sha256: 23d5cd415a31b68ffe941ed042feb5f0c0180849c805fa26bf1f8f35c7b57cc8
cases_sha256: 41e98c462ed4f54276132f842beb458964dbb6a8fc180f0c27eea6a9ebb320c1
owned: Program.cs
licence: CDLA-Permissive-2.0
notice: extra/reserve/corpus/csharp2/codenet-p01094-csharp.base/NOTICE.md
---
tier: pro
PATHS: Program.cs
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=csharp2 source=codenet/p01094 kind=spec-impl

# Look for the Winner! (C#)

## The task

### Look for the Winner!

The citizens of TKB City are famous for their deep love in elections and vote counting. Today they hold an election for the next chairperson of the electoral commission. Now the voting has just been closed and the counting is going to start. The TKB citizens have strong desire to know the winner as early as possible during vote counting.

The election candidate receiving the most votes shall be the next chairperson. Suppose for instance that we have three candidates *A*, *B*, and *C* and ten votes. Suppose also that we have already counted six of the ten votes and the vote counts of *A*, *B*, and *C* are four, one, and one, respectively. At this moment, every candidate has a chance to receive four more votes and so everyone can still be the winner. However, if the next vote counted is cast for *A*, *A* is ensured to be the winner since *A* already has five votes and *B* or *C* can have at most four votes at the end. In this example, therefore, the TKB citizens can know the winner just when the seventh vote is counted.

Your mission is to write a program that receives every vote counted, one by one, identifies the winner, and determines when the winner gets ensured.

### Input

The input consists of at most 1500 datasets, each consisting of two lines in the following format.

*n*
*c*_{1} *c*_{2} … *c_{n}*

*n* in the first line represents the number of votes, and is a positive integer no greater than 100. The second line represents the *n* votes, separated by a space. Each *c_{i}* (1 ≤ *i* ≤ *n*) is a single uppercase letter, *i.e.* one of 'A' through 'Z'. This represents the election candidate for which the *i*-th vote was cast. Counting shall be done in the given order from *c*_{1} to *c_{n}*.

You should assume that at least two stand as candidates even when all the votes are cast for one candidate.

The end of the input is indicated by a line containing a zero.

### Output

For each dataset, unless the election ends in a tie, output a single line containing an uppercase letter *c* and an integer *d* separated by a space: *c* should represent the election winner and *d* should represent after counting how many votes the winner is identified. Otherwise, that is, if the election ends in a tie, output a single line containing `TIE'.

### Sample Input

```
1
A
4
A A B B
5
L M N L N
6
K K K K K K
6
X X X Y Z X
10
A A A B A C A C C B
10
U U U U U V V W W W
0
```

### Output for the Sample Input

```
A 1
TIE
TIE
K 4
X 5
A 7
U 8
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

Adapted from IBM/Project_CodeNet `Project_CodeNet/problem_descriptions/p01094.html` at `Project_Code` (CDLA-Permissive-2.0, Project CodeNet 1.0.0, IBM Research (Puri et al., "CodeNet: A Large-Scale AI for Code Dataset for Learning a Diversity of Coding Tasks", arXiv:2105.12655, 2021), CDLA-Permissive-2.0, https://github.com/IBM/Project_CodeNet. Problem originally from AIZU Online Judge; solutions submitted to that judge by their authors.); see `NOTICE.md`.
