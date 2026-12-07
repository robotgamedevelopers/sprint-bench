---
family: corpus
slot: codecontests-1512-f-education-java
language: java2
corpus_language: java
revision: 1
base: 6e9df8460c145642e97873bce4b1b90083afd577
base_files_sha256: 2b81f47208853a6512744f590574c330a0d59a0ae9db471f6b773e336b9ac9a6
cases_sha256: cfce046236f108b070d0acf968bf6e0a887afb577d3619ce1afe247a7260222f
owned: Main.java
licence: CC-BY-4.0
notice: extra/reserve/corpus/java2/codecontests-1512-f-education-java.base/NOTICE.md
---
tier: pro
PATHS: Main.java
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=java2 source=codecontests/1512-f-education kind=spec-impl

# Education (Java)

## The task

Polycarp is wondering about buying a new computer, which costs c tugriks. To do this, he wants to get a job as a programmer in a big company.

There are n positions in Polycarp's company, numbered starting from one. An employee in position i earns a[i] tugriks every day. The higher the position number, the more tugriks the employee receives. Initially, Polycarp gets a position with the number 1 and has 0 tugriks.

Each day Polycarp can do one of two things: 

  * If Polycarp is in the position of x, then he can earn a[x] tugriks. 
  * If Polycarp is in the position of x (x < n) and has at least b[x] tugriks, then he can spend b[x] tugriks on an online course and move to the position x+1. 



For example, if n=4, c=15, a=[1, 3, 10, 11], b=[1, 2, 7], then Polycarp can act like this: 

  * On the first day, Polycarp is in the 1-st position and earns 1 tugrik. Now he has 1 tugrik; 
  * On the second day, Polycarp is in the 1-st position and move to the 2-nd position. Now he has 0 tugriks; 
  * On the third day, Polycarp is in the 2-nd position and earns 3 tugriks. Now he has 3 tugriks; 
  * On the fourth day, Polycarp is in the 2-nd position and is transferred to the 3-rd position. Now he has 1 tugriks; 
  * On the fifth day, Polycarp is in the 3-rd position and earns 10 tugriks. Now he has 11 tugriks; 
  * On the sixth day, Polycarp is in the 3-rd position and earns 10 tugriks. Now he has 21 tugriks; 
  * Six days later, Polycarp can buy himself a new computer. 



Find the minimum number of days after which Polycarp will be able to buy himself a new computer.

Input

The first line contains a single integer t (1 ≤ t ≤ 10^4). Then t test cases follow.

The first line of each test case contains two integers n and c (2 ≤ n ≤ 2 ⋅ 10^5, 1 ≤ c ≤ 10^9) — the number of positions in the company and the cost of a new computer.

The second line of each test case contains n integers a_1 ≤ a_2 ≤ … ≤ a_n (1 ≤ a_i ≤ 10^9).

The third line of each test case contains n - 1 integer b_1, b_2, …, b_{n-1} (1 ≤ b_i ≤ 10^9).

It is guaranteed that the sum of n over all test cases does not exceed 2 ⋅ 10^5.

Output

For each test case, output the minimum number of days after which Polycarp will be able to buy a new computer.

Example

Input


3
4 15
1 3 10 11
1 2 7
4 100
1 5 10 50
3 14 12
2 1000000000
1 1
1


Output


6
13
1000000000

## Interface

Write the whole program in `Main.java` (Java 21 (javac --release 21), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1512_F. Education` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1512/F), via codeforces-or-description2code.); see `NOTICE.md`.
