---
family: corpus
slot: codecontests-1370-e-binary-subsequence-rotation-lobster
language: lobster2
corpus_language: lobster
revision: 2
base: ff3ec3b3e1f347b5899c3243dae376ad6061c052
base_files_sha256: 4e85f35241e4e93a26a836453626b97199fd1f14eab8416d4fd0c2af7e0db080
cases_sha256: d0a4d4b9512989dafcdffdca68ce39d1c0e5ba7cd8a7ffac2a8af3a77e319cc3
owned: main.lobster
licence: CC-BY-4.0
notice: extra/frontier/corpus/lobster2/codecontests-1370-e-binary-subsequence-rotation-lobster.base/NOTICE.md
---
tier: heavy
PATHS: main.lobster
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lobster2 source=codecontests/1370-e-binary-subsequence-rotation kind=spec-impl

# Binary Subsequence Rotation (Lobster)

Naman has two binary strings s and t of length n (a binary string is a string which only consists of the characters "0" and "1"). He wants to convert s into t using the following operation as few times as possible.

In one operation, he can choose any subsequence of s and rotate it clockwise once.

For example, if s = 1110100, he can choose a subsequence corresponding to indices (1-based) \{2, 6, 7 \} and rotate them clockwise. The resulting string would then be s = 1010110.

A string a is said to be a subsequence of string b if a can be obtained from b by deleting some characters without changing the ordering of the remaining characters.

To perform a clockwise rotation on a sequence c of size k is to perform an operation which sets c_1:=c_k, c_2:=c_1, c_3:=c_2, …, c_k:=c_{k-1} simultaneously.

Determine the minimum number of operations Naman has to perform to convert s into t or say that it is impossible. 

Input

The first line contains a single integer n (1 ≤ n ≤ 10^6) — the length of the strings.

The second line contains the binary string s of length n.

The third line contains the binary string t of length n.

Output

If it is impossible to convert s to t after any number of operations, print -1.

Otherwise, print the minimum number of operations required.

Examples

Input


6
010000
000001


Output


1

Input


10
1111100000
0000011111


Output


5

Input


8
10101010
01010101


Output


1

Input


10
1111100000
1111100001


Output


-1

Note

In the first test, Naman can choose the subsequence corresponding to indices \{2, 6\} and rotate it once to convert s into t.

In the second test, he can rotate the subsequence corresponding to all indices 5 times. It can be proved, that it is the minimum required number of operations.

In the last test, it is impossible to convert s into t.

## Interface

Write the whole Lobster program in `main.lobster`. Read the input from standard input. Print the answer to standard output. The judge compares whitespace-separated tokens. Use only the standard library. Edit only the file listed in PATHS.

The starter provides `read_input_line()`. Call it once for each row specified in Input. It joins the runtime’s 999-byte reads into a complete row and removes the line ending. A blank row and a read after EOF both return an empty string.

## Checking

Run `python3 tests/check.py` to check the published examples.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1370/E), via codeforces-or-description2code. See `NOTICE.md`.
