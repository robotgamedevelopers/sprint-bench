---
family: corpus
slot: codecontests-402-a-nuts-c
language: c2
corpus_language: c
revision: 1
base: 031e40217eac101f79a6900d4863399060667e5b
base_files_sha256: 65cc3534f637ca821163d944468fe7a8a580a786adf53944f4f0c74ffa6fcc3a
cases_sha256: c3f1bc65efe5e9ce6ee5c8ff3453077983e2b8c75c98096338c4f2122435b34b
owned: main.c
licence: CC-BY-4.0
notice: extra/flash/corpus/c2/codecontests-402-a-nuts-c.base/NOTICE.md
---
tier: flash
PATHS: main.c
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=c2 source=codecontests/402-a-nuts kind=spec-impl

# Nuts (C)

## The task

You have a nuts and lots of boxes. The boxes have a wonderful feature: if you put x (x ≥ 0) divisors (the spacial bars that can divide a box) to it, you get a box, divided into x + 1 sections.

You are minimalist. Therefore, on the one hand, you are against dividing some box into more than k sections. On the other hand, you are against putting more than v nuts into some section of the box. What is the minimum number of boxes you have to use if you want to put all the nuts in boxes, and you have b divisors?

Please note that you need to minimize the number of used boxes, not sections. You do not have to minimize the number of used divisors.

Input

The first line contains four space-separated integers k, a, b, v (2 ≤ k ≤ 1000; 1 ≤ a, b, v ≤ 1000) — the maximum number of sections in the box, the number of nuts, the number of divisors and the capacity of each section of the box.

Output

Print a single integer — the answer to the problem.

Examples

Input

3 10 3 3


Output

2


Input

3 10 1 3


Output

3


Input

100 100 1 1000


Output

1

Note

In the first sample you can act like this: 

  * Put two divisors to the first box. Now the first box has three sections and we can put three nuts into each section. Overall, the first box will have nine nuts. 
  * Do not put any divisors into the second box. Thus, the second box has one section for the last nut. 



In the end we've put all the ten nuts into boxes.

The second sample is different as we have exactly one divisor and we put it to the first box. The next two boxes will have one section each.

## Interface

Write the whole program in `main.c` (C11 (cc -std=c11), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 402_A. Nuts` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/402/A), via codeforces-or-description2code.); see `NOTICE.md`.
