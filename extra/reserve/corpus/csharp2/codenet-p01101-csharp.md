---
family: corpus
slot: codenet-p01101-csharp
language: csharp2
corpus_language: csharp
revision: 1
base: 51ccd23d8e9f627e9853ec399baf5947f2dca3d6
base_files_sha256: 46ddb1e1a31f40bfc4af4941c0c22ddeac289f499520ee3c41e27759c71f0337
cases_sha256: 9baa01e0947fa3da2b1fe72c1d7a12b24ae9307a7a6366abeccbb667b9c8b8e0
owned: Program.cs
licence: CDLA-Permissive-2.0
notice: extra/reserve/corpus/csharp2/codenet-p01101-csharp.base/NOTICE.md
---
tier: pro
PATHS: Program.cs
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=csharp2 source=codenet/p01101 kind=spec-impl

# Taro's Shopping (C#)

## The task

### Taro's Shopping

Mammy decided to give Taro his first shopping experience. Mammy tells him to choose any two items he wants from those listed in the shopping catalogue, but Taro cannot decide which two, as all the items look attractive. Thus he plans to buy the pair of two items with the highest price sum, not exceeding the amount Mammy allows. As getting two of the same item is boring, he wants two different items.

You are asked to help Taro select the two items. The price list for all of the items is given. Among pairs of two items in the list, find the pair with the highest price sum not exceeding the allowed amount, and report the sum. Taro is buying two items, not one, nor three, nor more. Note that, two or more items in the list may be priced equally.

### Input

The input consists of multiple datasets, each in the following format.

```
n m
a_{1} a_{2} ... a_{n}
```

A dataset consists of two lines. In the first line, the number of items *n* and the maximum payment allowed *m* are given. *n* is an integer satisfying 2 ≤ *n* ≤ 1000. *m* is an integer satisfying 2 ≤ *m* ≤ 2,000,000. In the second line, prices of *n* items are given. *a_{i}* (1 ≤ *i* ≤ *n*) is the price of the *i*-th item. This value is an integer greater than or equal to 1 and less than or equal to 1,000,000.

The end of the input is indicated by a line containing two zeros. The sum of *n*'s of all the datasets does not exceed 50,000.

### Output

For each dataset, find the pair with the highest price sum not exceeding the allowed amount *m* and output the sum in a line. If the price sum of every pair of items exceeds *m*, output `NONE` instead.

### Sample Input

```
3 45
10 20 30
6 10
1 2 5 8 9 11
7 100
11 34 83 47 59 29 70
4 100
80 70 60 50
4 20
10 5 10 16
0 0
```

### Output for the Sample Input

```
40
10
99
NONE
20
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

Adapted from IBM/Project_CodeNet `Project_CodeNet/problem_descriptions/p01101.html` at `Project_Code` (CDLA-Permissive-2.0, Project CodeNet 1.0.0, IBM Research (Puri et al., "CodeNet: A Large-Scale AI for Code Dataset for Learning a Diversity of Coding Tasks", arXiv:2105.12655, 2021), CDLA-Permissive-2.0, https://github.com/IBM/Project_CodeNet. Problem originally from AIZU Online Judge; solutions submitted to that judge by their authors.); see `NOTICE.md`.
