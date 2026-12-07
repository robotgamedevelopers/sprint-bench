---
family: corpus
slot: codecontests-899-a-splitting-in-teams-lobster
language: lobster2
corpus_language: lobster
revision: 1
base: 5e36dfc71a46ebef5e485ad525bfd4ac6e49973d
base_files_sha256: cbc4ca0ecde8fd2c71e98da8b52bdbeef01c75140767478e0b1c7a88873007ec
cases_sha256: 0d59635a1958609de39d8ca9699bb82fe3ab5d5cb8da9dcb2832205985992fdd
owned: main.lobster
licence: CC-BY-4.0
notice: extra/reserve/corpus/lobster2/codecontests-899-a-splitting-in-teams-lobster.base/NOTICE.md
---
tier: flash
PATHS: main.lobster
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lobster2 source=codecontests/899-a-splitting-in-teams kind=spec-impl

# Splitting in Teams (Lobster)

There were n groups of students which came to write a training contest. A group is either one person who can write the contest with anyone else, or two people who want to write the contest in the same team.

The coach decided to form teams of exactly three people for this training. Determine the maximum number of teams of three people he can form. It is possible that he can't use all groups to form teams. For groups of two, either both students should write the contest, or both should not. If two students from a group of two will write the contest, they should be in the same team.

Input

The first line contains single integer n (2 ≤ n ≤ 2·10^5) — the number of groups.

The second line contains a sequence of integers a1, a2, ..., an (1 ≤ ai ≤ 2), where ai is the number of people in group i.

Output

Print the maximum number of teams of three people the coach can form.

Examples

Input

4
1 1 2 1


Output

1


Input

2
2 2


Output

0


Input

7
2 2 2 1 1 1 1


Output

3


Input

3
1 1 1


Output

1

Note

In the first example the coach can form one team. For example, he can take students from the first, second and fourth groups.

In the second example he can't make a single team.

In the third example the coach can form three teams. For example, he can do this in the following way:

  * The first group (of two people) and the seventh group (of one person), 
  * The second group (of two people) and the sixth group (of one person), 
  * The third group (of two people) and the fourth group (of one person).

## Interface

Write the whole program in `main.lobster` (Lobster v2026.8, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

Run `python3 tests/check.py`. Edit only `main.lobster`.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/899/A), via codeforces-or-description2code. See `NOTICE.md`.
