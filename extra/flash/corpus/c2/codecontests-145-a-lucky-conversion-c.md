---
family: corpus
slot: codecontests-145-a-lucky-conversion-c
language: c2
corpus_language: c
revision: 2
base: bede71356df5d3835f17eef0a628854081d0976e
base_files_sha256: f4292524329a537d5d75f4bbe40ae802c739f2bdd5454b520b289f2987955182
cases_sha256: 0a4a39a807cbc24ea6c189fe5fec4ed7bd708cfb3d165c61d2eb7fefab0b1237
owned: main.c
licence: CC-BY-4.0
notice: extra/flash/corpus/c2/codecontests-145-a-lucky-conversion-c.base/NOTICE.md
---
tier: flash
PATHS: main.c
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=c2 source=codecontests/145-a-lucky-conversion kind=spec-impl

# Lucky Conversion (C)

## The task

Petya loves lucky numbers very much. Everybody knows that lucky numbers are positive integers whose decimal record contains only the lucky digits 4 and 7. For example, numbers 47, 744, 4 are lucky and 5, 17, 467 are not.

Petya has two strings a and b of the same length n. The strings consist only of lucky digits. Petya can perform operations of two types: 

  * replace any one digit from string a by its opposite (i.e., replace 4 by 7 and 7 by 4); 
  * swap any pair of digits in string a. 



Petya is interested in the minimum number of operations that are needed to make string a equal to string b. Help him with the task.

Input

The first and the second line contains strings a and b, correspondingly. Strings a and b have equal lengths and contain only lucky digits. The strings are not empty, their length does not exceed 10^5.

Output

Print on the single line the single number — the minimum number of operations needed to convert string a into string b.

Examples

Input

47
74


Output

1


Input

774
744


Output

1


Input

777
444


Output

3

Note

In the first sample it is enough simply to swap the first and the second digit.

In the second sample we should replace the second digit with its opposite.

In the third number we should replace all three digits with their opposites.

## Interface

Write the whole program in `main.c` (C11 (cc -std=c11), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 145_A. Lucky Conversion` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/145/A), via codeforces-or-description2code.); see `NOTICE.md`.
