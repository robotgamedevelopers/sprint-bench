---
family: corpus
slot: codecontests-789-a-anastasia-and-pebbles-moo
language: moo2
corpus_language: moo
revision: 1
base: 50c22a231e4acee17a66148dfa59eb5687843119
base_files_sha256: 85cb16b4faaca34c6c4c8bb7304dd042cef883c0003b06dbd17c4a5e6f0f5705
cases_sha256: 6cf8030a695f0c53549ce8527fc1c9d3ea790ab23cf070a0ff1ef1122bf3626f
owned: main.moo
licence: CC-BY-4.0
notice: extra/reserve/corpus/moo2/codecontests-789-a-anastasia-and-pebbles-moo.base/NOTICE.md
---
tier: pro
PATHS: main.moo
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=moo2 source=codecontests/789-a-anastasia-and-pebbles kind=spec-impl

# Anastasia and pebbles (Moo)

Anastasia loves going for a walk in Central Uzhlyandian Park. But she became uninterested in simple walking, so she began to collect Uzhlyandian pebbles. At first, she decided to collect all the pebbles she could find in the park.

She has only two pockets. She can put at most k pebbles in each pocket at the same time. There are n different pebble types in the park, and there are wi pebbles of the i-th type. Anastasia is very responsible, so she never mixes pebbles of different types in same pocket. However, she can put different kinds of pebbles in different pockets at the same time. Unfortunately, she can't spend all her time collecting pebbles, so she can collect pebbles from the park only once a day.

Help her to find the minimum number of days needed to collect all the pebbles of Uzhlyandian Central Park, taking into consideration that Anastasia can't place pebbles of different types in same pocket.

Input

The first line contains two integers n and k (1 ≤ n ≤ 10^5, 1 ≤ k ≤ 10^9) — the number of different pebble types and number of pebbles Anastasia can place in one pocket.

The second line contains n integers w1, w2, ..., wn (1 ≤ wi ≤ 10^4) — number of pebbles of each type. 

Output

The only line of output contains one integer — the minimum number of days Anastasia needs to collect all the pebbles.

Examples

Input

3 2
2 3 4


Output

3


Input

5 4
3 1 8 9 7


Output

5

Note

In the first sample case, Anastasia can collect all pebbles of the first type on the first day, of second type — on the second day, and of third type — on the third day.

Optimal sequence of actions in the second sample case: 

  * In the first day Anastasia collects 8 pebbles of the third type. 
  * In the second day she collects 8 pebbles of the fourth type. 
  * In the third day she collects 3 pebbles of the first type and 1 pebble of the fourth type. 
  * In the fourth day she collects 7 pebbles of the fifth type. 
  * In the fifth day she collects 1 pebble of the second type.

## Interface

Write the whole program in `main.moo` (Moo 1.3, standard library only). It receives the input bytes in lower-case hexadecimal as its first program vararg. Write the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

Run `python3 tests/check.py`. Edit only `main.moo`.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/789/A), via codeforces-or-description2code. See `NOTICE.md`.
