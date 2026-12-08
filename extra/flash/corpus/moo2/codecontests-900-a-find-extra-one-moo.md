---
family: corpus
slot: codecontests-900-a-find-extra-one-moo
language: moo2
corpus_language: moo
revision: 1
base: 798ee77c49524d1f1b6e6f8b01e915359b574cfa
base_files_sha256: 6a8b52b0d1f1ce200ef06b30d2a4b28ce022767446cd59a57aea27bf248fcc57
cases_sha256: 4343bef4db0194bfa84fe67638c554ede949eeedf0b5b6aac5111bddc0abfe12
owned: main.moo
licence: CC-BY-4.0
notice: extra/flash/corpus/moo2/codecontests-900-a-find-extra-one-moo.base/NOTICE.md
---
tier: pro
PATHS: main.moo
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=moo2 source=codecontests/900-a-find-extra-one kind=spec-impl

# Find Extra One (Moo)

You have n distinct points on a plane, none of them lie on OY axis. Check that there is a point after removal of which the remaining points are located on one side of the OY axis.

Input

The first line contains a single positive integer n (2 ≤ n ≤ 10^5).

The following n lines contain coordinates of the points. The i-th of these lines contains two single integers xi and yi (|xi|, |yi| ≤ 10^9, xi ≠ 0). No two points coincide.

Output

Print "Yes" if there is such a point, "No" — otherwise.

You can print every letter in any case (upper or lower).

Examples

Input

3
1 1
-1 -1
2 -1


Output

Yes

Input

4
1 1
2 2
-1 1
-2 2


Output

No

Input

3
1 2
2 1
4 60


Output

Yes

Note

In the first example the second point can be removed.

In the second example there is no suitable for the condition point.

In the third example any point can be removed.

## Interface

Write the whole program in `main.moo` (Moo 1.3, standard library only). It receives the input bytes in lower-case hexadecimal as its first program vararg. Write the answer to standard output.
The output is compared as whitespace-separated tokens, ignoring letter case.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

Run `python3 tests/check.py`. Edit only `main.moo`.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/900/A), via codeforces-or-description2code. See `NOTICE.md`.
