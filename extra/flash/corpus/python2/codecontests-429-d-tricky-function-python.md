---
family: corpus
slot: codecontests-429-d-tricky-function-python
language: python2
corpus_language: python
revision: 1
base: a08619dfc582050105a843c3f796a17207c312c0
base_files_sha256: 610c9fdd9d88589eebc88e955ba40f71d5b60a7dd11f2d182bad00c5c6df46a1
cases_sha256: 92301eeac76635bb0507e021e69a0b40e72e6bbe9a86c866d41da26c0d2113de
owned: main.py
licence: CC-BY-4.0
notice: extra/flash/corpus/python2/codecontests-429-d-tricky-function-python.base/NOTICE.md
---
tier: heavy
PATHS: main.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=codecontests/429-d-tricky-function kind=spec-impl

# Tricky Function (Python)

## The task

Iahub and Sorin are the best competitive programmers in their town. However, they can't both qualify to an important contest. The selection will be made with the help of a single problem. Blatnatalag, a friend of Iahub, managed to get hold of the problem before the contest. Because he wants to make sure Iahub will be the one qualified, he tells Iahub the following task.

You're given an (1-based) array a with n elements. Let's define function f(i, j) (1 ≤ i, j ≤ n) as (i - j)^2 + g(i, j)^2. Function g is calculated by the following pseudo-code:
    
    
      
    int g(int i, int j) {  
        int sum = 0;  
        for (int k = min(i, j) + 1; k <= max(i, j); k = k + 1)  
            sum = sum + a[k];  
        return sum;  
    }  
    

Find a value min { f(i, j) | 1 ≤ i, j ≤ n and i ≠ j }.

Probably by now Iahub already figured out the solution to this problem. Can you?

Input

The first line of input contains a single integer n (2 ≤ n ≤ 100000). Next line contains n integers a[1], a[2], ..., a[n] ( -10^4 ≤ a[i] ≤ 10^4). 

Output

Output a single integer — the value of min { f(i, j) | 1 ≤ i, j ≤ n and i ≠ j }.

Examples

Input

4
1 0 0 -1


Output

1


Input

2
1 -1


Output

2

## Interface

Write the whole program in `main.py` (Python 3.11, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) runs your program on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 429_D. Tricky Function` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/429/D), via codeforces-or-description2code.); see `NOTICE.md`.
