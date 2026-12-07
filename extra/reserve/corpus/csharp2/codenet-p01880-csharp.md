---
family: corpus
slot: codenet-p01880-csharp
language: csharp2
corpus_language: csharp
revision: 1
base: 86b103231ede56c83b81d7e85eb0330c8eb16c5d
base_files_sha256: 1a46eda0eb0a0851225028beac60cc1be70cc333328ba2375d3eb9de2cbc691f
cases_sha256: 73bd164fccfd0d5b97772275606e636abc507b8ede335eee626663a82f59467e
owned: Program.cs
licence: CDLA-Permissive-2.0
notice: extra/reserve/corpus/csharp2/codenet-p01880-csharp.base/NOTICE.md
---
tier: pro
PATHS: Program.cs
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=csharp2 source=codenet/p01880 kind=spec-impl

# Best Matched Pair (C#)

## The task

### Best Matched Pair

You are working for a worldwide game company as an engineer in Tokyo. This company holds an annual event for all the staff members of the company every summer. This year's event will take place in Tokyo. You will participate in the event on the side of the organizing staff. And you have been assigned to plan a recreation game which all the participants will play at the same time.

After you had thought out various ideas, you designed the rules of the game as below.

-  Each player is given a positive integer before the start of the game.
-  Each player attempts to make a pair with another player in this game, and formed pairs compete with each other by comparing the products of two integers.
-  Each player can change the partner any number of times before the end of the game, but cannot have two or more partners at the same time.
-  At the end of the game, the pair with the largest product wins the game.

In addition, regarding the given integers, the next condition must be satisfied for making a pair.

-  The sequence of digits obtained by considering the product of the two integers of a pair as a string must be increasing and consecutive from left to right. For example, 2, 23, and 56789 meet this condition, but 21, 334, 135 or 89012 do not.

Setting the rules as above, you noticed that multiple pairs may be the winners who have the same product depending on the situation. However, you can find out what is the largest product of two integers when a set of integers is given.

Your task is, given a set of distinct integers which will be assigned to the players, to compute the largest possible product of two integers, satisfying the rules of the game mentioned above.

### Input

The input consists of a single test case formatted as follows.

$N$
$a_1$ $a_2$ ... $a_N$

The first line contains a positive integer $N$ which indicates the number of the players of the game. $N$ is an integer between 1 and 1,000. The second line has $N$ positive integers that indicate the numbers given to the players. For $i = 1, 2, ... , N - 1$, there is a space between $a_i$ and $a_{i+1}$. $a_i$ is between 1 and 10,000 for $i = 1, 2, ..., N$, and if $i \ne j$, then $a_i \ne a_j$.

### Output

Print the largest possible product of the two integers satisfying the conditions for making a pair. If any two players cannot make a pair, print -1.

### Sample Input 1

```
2
1 2
```

### Output for the Sample Input 1

```
2
```

### Sample Input 2

```
3
3 22 115
```

### Output for the Sample Input 2

```
345
```

### Sample Input 3

```
2
1 11
```

### Output for the Sample Input 3

```
-1
```

### Sample Input 4

```
2
5 27
```

### Output for the Sample Input 4

```
-1
```

### Sample Input 5

```
2
17 53
```

### Output for the Sample Input 5

```
-1
```

### Sample Input 6

```
10
53 43 36 96 99 2 27 86 93 23
```

### Output for the Sample Input 6

```
3456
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

Adapted from IBM/Project_CodeNet `Project_CodeNet/problem_descriptions/p01880.html` at `Project_Code` (CDLA-Permissive-2.0, Project CodeNet 1.0.0, IBM Research (Puri et al., "CodeNet: A Large-Scale AI for Code Dataset for Learning a Diversity of Coding Tasks", arXiv:2105.12655, 2021), CDLA-Permissive-2.0, https://github.com/IBM/Project_CodeNet. Problem originally from AIZU Online Judge; solutions submitted to that judge by their authors.); see `NOTICE.md`.
