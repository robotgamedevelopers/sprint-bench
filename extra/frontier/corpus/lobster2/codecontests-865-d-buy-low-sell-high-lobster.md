---
family: corpus
slot: codecontests-865-d-buy-low-sell-high-lobster
language: lobster2
corpus_language: lobster
revision: 2
base: 6237f54c41dc3453ceccb14a91d1c37b61cef4a9
base_files_sha256: 392133648d2a8b4f6458b80454fe38c38eb57f2ee514b7c79c144c5fb57c8b1e
cases_sha256: 2ba3f834766c4198ccb258a7cc67de9a868e570d9fb4a02743799cf768c04007
owned: main.lobster
licence: CC-BY-4.0
notice: extra/frontier/corpus/lobster2/codecontests-865-d-buy-low-sell-high-lobster.base/NOTICE.md
---
tier: heavy
PATHS: main.lobster
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lobster2 source=codecontests/865-d-buy-low-sell-high kind=spec-impl

# Buy Low Sell High (Lobster)

You can perfectly predict the price of a certain stock for the next N days. You would like to profit on this knowledge, but only want to transact one share of stock per day. That is, each day you will either buy one share, sell one share, or do nothing. Initially you own zero shares, and you cannot sell shares when you don't own any. At the end of the N days you would like to again own zero shares, but want to have as much money as possible.

Input

Input begins with an integer N (2 ≤ N ≤ 3·10^5), the number of days.

Following this is a line with exactly N integers p1, p2, ..., pN (1 ≤ pi ≤ 10^6). The price of one share of stock on the i-th day is given by pi.

Output

Print the maximum amount of money you can end up with at the end of N days.

Examples

Input

9
10 5 4 7 9 12 6 2 10


Output

20


Input

20
3 1 4 1 5 9 2 6 5 3 5 8 9 7 9 3 2 3 8 4


Output

41

Note

In the first example, buy a share at 5, buy another at 4, sell one at 9 and another at 12. Then buy at 2 and sell at 10. The total profit is  - 5 - 4 + 9 + 12 - 2 + 10 = 20.

## Interface

Write the whole Lobster program in `main.lobster`. Read the input from standard input. Print the answer to standard output. The judge compares whitespace-separated tokens. Use only the standard library. Edit only the file listed in PATHS.

The starter provides `read_input_line()`. Call it once for each row specified in Input. It joins the runtime’s 999-byte reads into a complete row and removes the line ending. A blank row and a read after EOF both return an empty string.

## Checking

Run `python3 tests/check.py` to check the published examples.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/865/D), via codeforces-or-description2code. See `NOTICE.md`.
