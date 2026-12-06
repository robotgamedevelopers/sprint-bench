---
family: corpus
slot: codecontests-644-b-processing-queries-java
language: java2
corpus_language: java
revision: 1
base: 209ea4efe4d7e21264851097fe59fa29655e4044
base_files_sha256: 38eafbe9bab11cf26afa00d2bd2e09a2c04383283c2c899dce776c27b0621fef
cases_sha256: 6921c5f2a2ddb1123954180329dbe6a34233bfdecee65e57872a71e6fa69f8e2
owned: Main.java
licence: CC-BY-4.0
notice: extra/reserve/corpus/java2/codecontests-644-b-processing-queries-java.base/NOTICE.md
---
tier: pro
PATHS: Main.java
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=java2 source=codecontests/644-b-processing-queries kind=spec-impl

# Processing Queries (Java)

## The task

In this problem you have to simulate the workflow of one-thread server. There are n queries to process, the i-th will be received at moment ti and needs to be processed for di units of time. All ti are guaranteed to be distinct.

When a query appears server may react in three possible ways: 

  1. If server is free and query queue is empty, then server immediately starts to process this query. 
  2. If server is busy and there are less than b queries in the queue, then new query is added to the end of the queue. 
  3. If server is busy and there are already b queries pending in the queue, then new query is just rejected and will never be processed. 



As soon as server finished to process some query, it picks new one from the queue (if it's not empty, of course). If a new query comes at some moment x, and the server finishes to process another query at exactly the same moment, we consider that first query is picked from the queue and only then new query appears.

For each query find the moment when the server will finish to process it or print -1 if this query will be rejected.

Input

The first line of the input contains two integers n and b (1 ≤ n, b ≤ 200 000) — the number of queries and the maximum possible size of the query queue.

Then follow n lines with queries descriptions (in chronological order). Each description consists of two integers ti and di (1 ≤ ti, di ≤ 10^9), where ti is the moment of time when the i-th query appears and di is the time server needs to process it. It is guaranteed that ti - 1 < ti for all i > 1.

Output

Print the sequence of n integers e1, e2, ..., en, where ei is the moment the server will finish to process the i-th query (queries are numbered in the order they appear in the input) or  - 1 if the corresponding query will be rejected.

Examples

Input

5 1
2 9
4 8
10 9
15 2
19 1


Output

11 19 -1 21 22 


Input

4 1
2 8
4 8
10 9
15 2


Output

10 18 27 -1 

Note

Consider the first sample. 

  1. The server will start to process first query at the moment 2 and will finish to process it at the moment 11. 
  2. At the moment 4 second query appears and proceeds to the queue. 
  3. At the moment 10 third query appears. However, the server is still busy with query 1, b = 1 and there is already query 2 pending in the queue, so third query is just rejected. 
  4. At the moment 11 server will finish to process first query and will take the second query from the queue. 
  5. At the moment 15 fourth query appears. As the server is currently busy it proceeds to the queue. 
  6. At the moment 19 two events occur simultaneously: server finishes to proceed the second query and the fifth query appears. As was said in the statement above, first server will finish to process the second query, then it will pick the fourth query from the queue and only then will the fifth query appear. As the queue is empty fifth query is proceed there. 
  7. Server finishes to process query number 4 at the moment 21. Query number 5 is picked from the queue. 
  8. Server finishes to process query number 5 at the moment 22.

## Interface

Write the whole program in `Main.java` (Java 21 (javac --release 21), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 5000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 644_B. Processing Queries` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/644/B), via codeforces-or-description2code.); see `NOTICE.md`.
