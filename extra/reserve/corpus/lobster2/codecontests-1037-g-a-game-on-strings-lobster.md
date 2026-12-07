---
family: corpus
slot: codecontests-1037-g-a-game-on-strings-lobster
language: lobster2
corpus_language: lobster
revision: 1
base: 6388e327d7929da6eed597769bcb486f6b17862e
base_files_sha256: 387b019f07a44fe22ae6d60680b0955cf2efc20b4f8cd1361d22ac975d4595ac
cases_sha256: 695a6ce2115211bb43f3f164574213f5c3b3e80f0f3dbc39b75a0ee8ce4bc49f
owned: main.lobster
licence: CC-BY-4.0
notice: extra/reserve/corpus/lobster2/codecontests-1037-g-a-game-on-strings-lobster.base/NOTICE.md
---
tier: pro
PATHS: main.lobster
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lobster2 source=codecontests/1037-g-a-game-on-strings kind=spec-impl

# A Game on Strings (Lobster)

Alice and Bob are playing a game on strings.

Initially, they have some string t. In one move the first player selects the character c present in t and erases all it's occurrences in t, thus splitting t into many smaller strings. The game then goes independently with each of the strings — to make the move player selects one of the strings and one of the characters there, deletes all occurrences and adds the remaining string back to the game.

Alice always starts the game, and then Alice and Bob take turns making moves. The player who is unable to make a move (because there is no string left) loses.

Alice and Bob used to always start with a string s, but recently they found out that this became too boring. Now before each game they choose two integers l and r such that 1 ≤ l ≤ r ≤ |s| and play the game with the string s_{l} s_{l+1} s_{l+2} … s_{r} instead.

Given the string s and integers l, r for each game. Find who is going to win each game assuming they are smart and are playing optimally.

Input

The first line contains the string s (1 ≤ |s| ≤ 10^5) consisting of lowercase English letters. This is the string Alice and Bob used to start with.

The second line contains a single integer m (1 ≤ m ≤ 10^5) — the number of games to analyze.

Each of the next m lines contains two integers l and r (1 ≤ l ≤ r ≤ |s|) — the bounds of the starting substring in the string s.

Output

For each game output a single line containing the name of the winner — "Alice" or "Bob" respectively.

Examples

Input

aaab
2
1 2
1 4


Output

Alice
Bob


Input

aaccbdb
2
5 7
1 7


Output

Alice
Alice

Note

In the first example, 

  1. In the first game the string "aa" is selected. Alice deletes character 'a' and Bob is unable to move. 
  2. In the second game the string "aaab" is selected. No matter what character Alice will delete, Bob deletes the other one and Alice is unable to move. 



In the second example Alice wins both game "bdb" and "aaccbdb".

To win game "bdb" Alice can erase symbol 'd', the game then goes independently on strings "b" and "b". Bob deletes one of this strings and the Alice deletes the other one and Bob is unable to move.

To win game "aaccbdb" Alice can erase symbol 'd', the game then goes independently on strings "aaccb" and "b". It is possible to show, that no matter what are the moves, the remaining game can only finish in exactly 4 moves, so the Bob will be unable to move after that.

## Interface

Write the whole Lobster program in `main.lobster`. Read the input from standard input. Print the answer to standard output. The judge compares whitespace-separated tokens. Use only the standard library. Edit only the file listed in PATHS.

## Checking

Run `python3 tests/check.py` to check the published examples.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1037/G), via codeforces-or-description2code. See `NOTICE.md`.
