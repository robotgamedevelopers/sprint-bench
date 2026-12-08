---
family: corpus
slot: codecontests-1047-b-cover-points-moo
language: moo2
corpus_language: moo
revision: 1
base: 24e697bb7c763fdd377efab02280f985d73d56a7
base_files_sha256: 34f1b0ca4042d0f7bdf1a93d64a58ef5ce18e56193778e4eaab6a50788cb5f32
cases_sha256: 5bf49eec2f69e255bf0353acea96cdef088ec788e52b8bb45d10552d4860d94a
owned: main.moo
licence: CC-BY-4.0
notice: extra/flash/corpus/moo2/codecontests-1047-b-cover-points-moo.base/NOTICE.md
---
tier: pro
PATHS: main.moo
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=moo2 source=codecontests/1047-b-cover-points kind=spec-impl

# Cover Points (Moo)

There are n points on the plane, (x_1,y_1), (x_2,y_2), …, (x_n,y_n).

You need to place an isosceles triangle with two sides on the coordinate axis to cover all points (a point is covered if it lies inside the triangle or on the side of the triangle). Calculate the minimum length of the shorter side of the triangle.

Input

First line contains one integer n (1 ≤ n ≤ 10^5).

Each of the next n lines contains two integers x_i and y_i (1 ≤ x_i,y_i ≤ 10^9).

Output

Print the minimum length of the shorter side of the triangle. It can be proved that it's always an integer.

Examples

Input

3
1 1
1 2
2 1


Output

3

Input

4
1 1
1 2
2 1
2 2


Output

4

Note

Illustration for the first example: <image>

Illustration for the second example: <image>

## Interface

Write the whole program in `main.moo` (Moo 1.3, standard library only). It receives the input bytes in lower-case hexadecimal as its first program vararg. Write the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

Run `python3 tests/check.py`. Edit only `main.moo`.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1047/B), via codeforces-or-description2code. See `NOTICE.md`.
