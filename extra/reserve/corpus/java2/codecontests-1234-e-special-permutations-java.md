---
family: corpus
slot: codecontests-1234-e-special-permutations-java
language: java2
corpus_language: java
revision: 1
base: 0f4ddd706b9865d4259a47796f495c3c6b536ba7
base_files_sha256: f971d07c12104d9beb0df48858dd430775c181296e43e7ad68553f32dfc38fa4
cases_sha256: 5f7d62d4c8f60f12fe3b4426280f6bfa4ad92f7263532b3a487af8fd85160fd7
owned: Main.java
licence: CC-BY-4.0
notice: extra/reserve/corpus/java2/codecontests-1234-e-special-permutations-java.base/NOTICE.md
---
tier: pro
PATHS: Main.java
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=java2 source=codecontests/1234-e-special-permutations kind=spec-impl

# Special Permutations (Java)

## The task

Let's define p_i(n) as the following permutation: [i, 1, 2, ..., i - 1, i + 1, ..., n]. This means that the i-th permutation is almost identity (i.e. which maps every element to itself) permutation but the element i is on the first position. Examples:

  * p_1(4) = [1, 2, 3, 4]; 
  * p_2(4) = [2, 1, 3, 4]; 
  * p_3(4) = [3, 1, 2, 4]; 
  * p_4(4) = [4, 1, 2, 3]. 



You are given an array x_1, x_2, ..., x_m (1 ≤ x_i ≤ n).

Let pos(p, val) be the position of the element val in p. So, pos(p_1(4), 3) = 3, pos(p_2(4), 2) = 1, pos(p_4(4), 4) = 1.

Let's define a function f(p) = ∑_{i=1}^{m - 1} |pos(p, x_i) - pos(p, x_{i + 1})|, where |val| is the absolute value of val. This function means the sum of distances between adjacent elements of x in p.

Your task is to calculate f(p_1(n)), f(p_2(n)), ..., f(p_n(n)).

Input

The first line of the input contains two integers n and m (2 ≤ n, m ≤ 2 ⋅ 10^5) — the number of elements in each permutation and the number of elements in x.

The second line of the input contains m integers (m, not n) x_1, x_2, ..., x_m (1 ≤ x_i ≤ n), where x_i is the i-th element of x. Elements of x can repeat and appear in arbitrary order.

Output

Print n integers: f(p_1(n)), f(p_2(n)), ..., f(p_n(n)).

Examples

Input


4 4
1 2 3 4


Output


3 4 6 5 


Input


5 5
2 1 5 3 5


Output


9 8 12 6 8 


Input


2 10
1 2 1 1 2 2 2 2 2 2


Output


3 3 

Note

Consider the first example:

x = [1, 2, 3, 4], so

  * for the permutation p_1(4) = [1, 2, 3, 4] the answer is |1 - 2| + |2 - 3| + |3 - 4| = 3; 
  * for the permutation p_2(4) = [2, 1, 3, 4] the answer is |2 - 1| + |1 - 3| + |3 - 4| = 4; 
  * for the permutation p_3(4) = [3, 1, 2, 4] the answer is |2 - 3| + |3 - 1| + |1 - 4| = 6; 
  * for the permutation p_4(4) = [4, 1, 2, 3] the answer is |2 - 3| + |3 - 4| + |4 - 1| = 5. 



Consider the second example:

x = [2, 1, 5, 3, 5], so

  * for the permutation p_1(5) = [1, 2, 3, 4, 5] the answer is |2 - 1| + |1 - 5| + |5 - 3| + |3 - 5| = 9; 
  * for the permutation p_2(5) = [2, 1, 3, 4, 5] the answer is |1 - 2| + |2 - 5| + |5 - 3| + |3 - 5| = 8; 
  * for the permutation p_3(5) = [3, 1, 2, 4, 5] the answer is |3 - 2| + |2 - 5| + |5 - 1| + |1 - 5| = 12; 
  * for the permutation p_4(5) = [4, 1, 2, 3, 5] the answer is |3 - 2| + |2 - 5| + |5 - 4| + |4 - 5| = 6; 
  * for the permutation p_5(5) = [5, 1, 2, 3, 4] the answer is |3 - 2| + |2 - 1| + |1 - 4| + |4 - 1| = 8.

## Interface

Write the whole program in `Main.java` (Java 21 (javac --release 21), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1234_E. Special Permutations` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1234/E), via codeforces-or-description2code.); see `NOTICE.md`.
