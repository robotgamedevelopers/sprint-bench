---
family: corpus
slot: codecontests-1037-g-a-game-on-strings-csharp
language: csharp2
corpus_language: csharp
revision: 1
base: 2d78c27be84ee10ec97edf2b3fc68289ac214ea5
base_files_sha256: 52d7378c86390dbfb48da806a24e485db1da817d756da04f2b63e4d9c2573bdb
cases_sha256: 165703fd3b51a16aec5cf1c24d33f19fc8becdd5afe1fd110f16b24b0bb8db86
owned: Program.cs
licence: CC-BY-4.0
notice: extra/reserve/corpus/csharp2/codecontests-1037-g-a-game-on-strings-csharp.base/NOTICE.md
---
tier: pro
PATHS: Program.cs
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=csharp2 source=codecontests/1037-g-a-game-on-strings kind=spec-impl

# A Game on Strings (C#)

## The task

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

Write the whole program in `Program.cs` (C# (.NET SDK 10, console app, no packages), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 4000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1037_G. A Game on Strings` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1037/G), via codeforces-or-description2code.); see `NOTICE.md`.
