---
family: corpus
slot: codecontests-432-a-choosing-teams-moo
language: moo2
corpus_language: moo
revision: 1
base: 657465546f481fc57a2b2aed02a4c8fe29f544d1
base_files_sha256: f951dbb37e72f2a0d628eeeb681b91593254cf2ebc9246955f1a20891e9e0797
cases_sha256: 29ffe8c1b44d728a48f166622cbbf48431aecaf27c600e076ff21da0cac853a8
owned: main.moo
licence: CC-BY-4.0
notice: extra/flash/corpus/moo2/codecontests-432-a-choosing-teams-moo.base/NOTICE.md
---
tier: pro
PATHS: main.moo
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=moo2 source=codecontests/432-a-choosing-teams kind=spec-impl

# Choosing Teams (Moo)

The Saratov State University Olympiad Programmers Training Center (SSU OPTC) has n students. For each student you know the number of times he/she has participated in the ACM ICPC world programming championship. According to the ACM ICPC rules, each person can participate in the world championship at most 5 times.

The head of the SSU OPTC is recently gathering teams to participate in the world championship. Each team must consist of exactly three people, at that, any person cannot be a member of two or more teams. What maximum number of teams can the head make if he wants each team to participate in the world championship with the same members at least k times?

Input

The first line contains two integers, n and k (1 ≤ n ≤ 2000; 1 ≤ k ≤ 5). The next line contains n integers: y1, y2, ..., yn (0 ≤ yi ≤ 5), where yi shows the number of times the i-th person participated in the ACM ICPC world championship.

Output

Print a single number — the answer to the problem.

Examples

Input

5 2
0 4 5 1 0


Output

1


Input

6 4
0 1 2 3 4 5


Output

0


Input

6 5
0 0 0 0 0 0


Output

2

Note

In the first sample only one team could be made: the first, the fourth and the fifth participants.

In the second sample no teams could be created.

In the third sample two teams could be created. Any partition into two teams fits.

## Interface

Write the whole program in `main.moo` (Moo 1.3, standard library only). It receives the input bytes in lower-case hexadecimal as its first program vararg. Write the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

Run `python3 tests/check.py`. Edit only `main.moo`.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/432/A), via codeforces-or-description2code. See `NOTICE.md`.
