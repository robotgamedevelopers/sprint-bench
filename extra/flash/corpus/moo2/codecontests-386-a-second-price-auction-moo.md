---
family: corpus
slot: codecontests-386-a-second-price-auction-moo
language: moo2
corpus_language: moo
revision: 1
base: 285d6e08f10eeb7257cd1767bb259bbb087aa39d
base_files_sha256: 11c2033f07167dc3ec7ae6361977fd44d4df3ce7994ded7ea5e9034328488141
cases_sha256: 74dbf9916c04f6a724c60aed7aacd1e0abb864eef7cdbec1f65572247797efab
owned: main.moo
licence: CC-BY-4.0
notice: extra/flash/corpus/moo2/codecontests-386-a-second-price-auction-moo.base/NOTICE.md
---
tier: pro
PATHS: main.moo
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=moo2 source=codecontests/386-a-second-price-auction kind=spec-impl

# Second-Price Auction (Moo)

In this problem we consider a special type of an auction, which is called the second-price auction. As in regular auction n bidders place a bid which is price a bidder ready to pay. The auction is closed, that is, each bidder secretly informs the organizer of the auction price he is willing to pay. After that, the auction winner is the participant who offered the highest price. However, he pay not the price he offers, but the highest price among the offers of other participants (hence the name: the second-price auction).

Write a program that reads prices offered by bidders and finds the winner and the price he will pay. Consider that all of the offered prices are different.

Input

The first line of the input contains n (2 ≤ n ≤ 1000) — number of bidders. The second line contains n distinct integer numbers p1, p2, ... pn, separated by single spaces (1 ≤ pi ≤ 10000), where pi stands for the price offered by the i-th bidder.

Output

The single output line should contain two integers: index of the winner and the price he will pay. Indices are 1-based.

Examples

Input

2
5 7


Output

2 5


Input

3
10 2 8


Output

1 8


Input

6
3 8 2 9 4 14


Output

6 9

## Interface

Write the whole program in `main.moo` (Moo 1.3, standard library only). It receives the input bytes in lower-case hexadecimal as its first program vararg. Write the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

Run `python3 tests/check.py`. Edit only `main.moo`.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/386/A), via codeforces-or-description2code. See `NOTICE.md`.
