---
family: corpus
slot: codenet-p02004-csharp
language: csharp2
corpus_language: csharp
revision: 1
base: 330680ddf162afa1d32ca6f9c7f902ddf340b209
base_files_sha256: 3fd647de25978e3d619accf1310bcfba81c51b4cf69fb0ae1cb0eb29317bccb1
cases_sha256: 2d591e04b36cf94e27d12b314387d9ceac80e9e6f9ad3ec7f4447846d70df907
owned: Program.cs
licence: CDLA-Permissive-2.0
notice: extra/reserve/corpus/csharp2/codenet-p02004-csharp.base/NOTICE.md
---
tier: pro
PATHS: Program.cs
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=csharp2 source=codenet/p02004 kind=spec-impl

# GuruGuru (C#)

## The task

### Problem A. GuruGuru

You are playing a game called *Guru Guru Gururin*. In this game, you can move with the vehicle called Gururin. There are two commands you can give to Gururin: 'R' and 'L'. When 'R' is sent, Gururin rotates clockwise by 90 degrees. Otherwise, when 'L' is sent, Gururin rotates counterclockwise by 90 degrees.

During the game, you noticed that Gururin obtains magical power by performing special commands. In short, Gururin obtains magical power every time when it performs one round in the clockwise direction from north to north. In more detail, the conditions under which magical power can be obtained is as follows.

- At the beginning of the special commands, Gururin faces north.
- At the end of special commands, Gururin faces north.
- Except for the beginning and the end of special commands, Gururin does not face north.
- During the special commands, Gururin faces north, east, south, and west one or more times, respectively, after the command of 'R'.

At the beginning of the game, Gururin faces north. For example, if the sequence of commands Gururin received in order is 'RRRR' or 'RRLRRLRR', Gururin can obtain magical power. Otherwise, if the sequence of commands is 'LLLL' or 'RLLR', Gururin cannot obtain magical power.

Your task is to calculate how many times Gururin obtained magical power throughout the game. In other words, given the sequence of the commands Gururin received, calculate how many special commands exists in it.

### Input

The input consists of a single test case in the format below.

```
$S$
```

The first line consists of a string $S$, which represents the sequence of commands Gururin received. $S$ consists of 'L' and 'R'. The length of $S$ is between $1$ and $10^3$ inclusive.

### Output

Print the number of times Gururin obtained magical power throughout the game in one line.

### Examples

### Sample Input 1

```
RRRRLLLLRRRR
```

### Output for Sample Input 1

```
2
```

### Sample Input 2

```
RLLRLLLLRRRLLLRRR
```

### Output for Sample Input 2

```
0
```

### Sample Input 3

```
LR
```

### Output for Sample Input 3

```
0
```

### Sample Input 4

```
RRLRRLRRRRLRRLRRRRLRRLRRRRLRRLRR
```

### Output for Sample Input 4

```
4
```

## Interface

Write the whole program in `Program.cs` (C# (.NET SDK 10, console app, no packages), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from IBM/Project_CodeNet `Project_CodeNet/problem_descriptions/p02004.html` at `Project_Code` (CDLA-Permissive-2.0, Project CodeNet 1.0.0, IBM Research (Puri et al., "CodeNet: A Large-Scale AI for Code Dataset for Learning a Diversity of Coding Tasks", arXiv:2105.12655, 2021), CDLA-Permissive-2.0, https://github.com/IBM/Project_CodeNet. Problem originally from AIZU Online Judge; solutions submitted to that judge by their authors.); see `NOTICE.md`.
