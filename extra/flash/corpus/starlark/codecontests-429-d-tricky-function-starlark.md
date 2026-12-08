---
family: corpus
slot: codecontests-429-d-tricky-function-starlark
language: starlark
corpus_language: starlark
revision: 1
base: 63903b695896f8b211dfd258633770dbabfb7a01
base_files_sha256: 7d278191592ea3a693c1d1749064f75d38a83da888b0edf7259eaed37e471277
cases_sha256: cd69e39d37361242aa8b25f1bed3beeb0309522afe72dc9718d95e3e199e8d97
owned: main.star
licence: CC-BY-4.0
notice: extra/flash/corpus/starlark/codecontests-429-d-tricky-function-starlark.base/NOTICE.md
---
tier: pro
PATHS: main.star
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=starlark source=codecontests/429-d-tricky-function kind=spec-impl

# Tricky Function (Starlark)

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

Write the whole program in `main.star` (Starlark (go.starlark.net, pinned), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) runs your program on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 429_D. Tricky Function` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/429/D), via codeforces-or-description2code.); see `NOTICE.md`.
