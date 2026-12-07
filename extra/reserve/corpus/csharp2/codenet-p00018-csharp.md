---
family: corpus
slot: codenet-p00018-csharp
language: csharp2
corpus_language: csharp
revision: 1
base: 0a0395f6967a579e322eae52be09a164d3741853
base_files_sha256: 2785b3dba7b3c30ae91cce07110c543ecb595ff268048e17036f0b403eb52133
cases_sha256: 5a57155b416f04c1f8f3b99e3f8a248e24581cb195594bc09572eca52e9a5e27
owned: Program.cs
licence: CDLA-Permissive-2.0
notice: extra/reserve/corpus/csharp2/codenet-p00018-csharp.base/NOTICE.md
---
tier: pro
PATHS: Program.cs
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=csharp2 source=codenet/p00018 kind=spec-impl

# Sorting Five Numbers (C#)

## The task

### Sorting Five Numbers

Write a program which reads five numbers and sorts them in descending order.

### Input

Input consists of five numbers $a$, $b$, $c$, $d$ and $e$ (-100000 ≤ $a$, $b$, $c$, $d$,$e$ ≤ 100000). The five numbers are separeted by a space.

### Output

Print the ordered numbers in a line. Adjacent numbers should be separated by a space.

### Sample Input

```
3 6 9 7 5
```

### Output for the Sample Input

```
9 7 6 5 3
```

## Interface

Write the whole program in `Program.cs` (C# (.NET SDK 10, console app, no packages), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from IBM/Project_CodeNet `Project_CodeNet/problem_descriptions/p00018.html` at `Project_Code` (CDLA-Permissive-2.0, Project CodeNet 1.0.0, IBM Research (Puri et al., "CodeNet: A Large-Scale AI for Code Dataset for Learning a Diversity of Coding Tasks", arXiv:2105.12655, 2021), CDLA-Permissive-2.0, https://github.com/IBM/Project_CodeNet. Problem originally from AIZU Online Judge; solutions submitted to that judge by their authors.); see `NOTICE.md`.
