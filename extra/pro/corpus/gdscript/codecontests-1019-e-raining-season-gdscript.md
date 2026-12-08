---
family: corpus
slot: codecontests-1019-e-raining-season-gdscript
language: gdscript
corpus_language: gdscript
revision: 2
base: c2e9c525d0a55d9931d7424653e88859c90517c2
base_files_sha256: af7f5636d84e65dd901a0ec4c7aa6a85624b8b2735d33647b814d558b3629200
cases_sha256: 20ca4a36d537580e22d7ae66da93deeec17b8eebe27eccb71a2a804cd3d5ee88
owned: main.gd
licence: CC-BY-4.0
notice: extra/pro/corpus/gdscript/codecontests-1019-e-raining-season-gdscript.base/NOTICE.md
---
tier: frontier
PATHS: main.gd
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=gdscript source=codecontests/1019-e-raining-season kind=spec-impl

# Raining season (GDScript)

## The task

By the year 3018, Summer Informatics School has greatly grown. Hotel «Berendeetronik» has been chosen as a location of the school. The camp consists of n houses with n-1 pathways between them. It is possible to reach every house from each other using the pathways.

Everything had been perfect until the rains started. The weather forecast promises that rains will continue for m days. A special squad of teachers was able to measure that the i-th pathway, connecting houses u_i and v_i, before the rain could be passed in b_i seconds. Unfortunately, the rain erodes the roads, so with every day the time to pass the road will increase by a_i seconds. In other words, on the t-th (from zero) day after the start of the rain, it will take a_i ⋅ t + b_i seconds to pass through this road.

Unfortunately, despite all the efforts of teachers, even in the year 3018 not all the students are in their houses by midnight. As by midnight all students have to go to bed, it is important to find the maximal time between all the pairs of houses for each day, so every student would know the time when he has to run to his house.

Find all the maximal times of paths between every pairs of houses after t=0, t=1, ..., t=m-1 days.

Input

In the first line you are given two integers n and m — the number of houses in the camp and the number of raining days (1 ≤ n ≤ 100 000; 1 ≤ m ≤ 1 000 000).

In the next n-1 lines you are given the integers u_i, v_i, a_i, b_i — description of pathways (1 ≤ u_i, v_i ≤ n; 0 ≤ a_i ≤ 10^5; 0 ≤ b_i ≤ 10^9). i-th pathway connects houses u_i and v_i, and in day t requires a_i ⋅ t + b_i seconds to pass through.

It is guaranteed that every two houses are connected by a sequence of pathways.

Output

Print m integers — the lengths of the longest path in the camp after a t=0, t=1, …, t=m-1 days after the start of the rain.

Example

Input

5 10
1 2 0 100
1 3 0 100
1 4 10 80
1 5 20 0


Output

200 200 200 210 220 230 260 290 320 350

Note

Let's consider the first example.

In the first three days (0 ≤ t ≤ 2) the longest path is between 2nd and 3rd houses, and its length is equal to 100+100=200 seconds.

In the third day (t=2) the road between houses 1 and 4 has length 100 and keeps increasing. So, in days t=2, 3, 4, 5 the longest path is between vertices 4 and (1 or 2), and has length 180+10t. Notice, that in the day t=2 there are three pathways with length 100, so there are three maximal paths of equal length.

In the sixth day (t=5) pathway between first and fifth houses get length 100. So in every day with t=5 and further the longest path is between houses 4 and 5 and has length 80+30t.

## Interface

Write the whole program in `main.gd` (GDScript (Godot 4.7.2 headless), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 3000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

The starter reads standard input as bytes and decodes the complete UTF-8 string. This preserves line separators, including blank lines. The supplied starter can be exercised before editing with `python3 tests/check_starter_input.py`.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1019_E. Raining season` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1019/E), via codeforces-or-description2code.); see `NOTICE.md`.
