---
family: corpus
slot: codecontests-1455-g-forbidden-value-lobster
language: lobster2
corpus_language: lobster
revision: 1
base: c21ff4e210bff00765e666dcd6ff83d11ab08f22
base_files_sha256: bd5198dc5d5d27e1654710991ad1cbc47335d69ab42e00e4b14f00dccd55239e
cases_sha256: 375f4cce91c31805a3f5a3fed6a9595cfa46fef93c71bab6b6b2d4aaf651e379
owned: main.lobster
licence: CC-BY-4.0
notice: extra/reserve/corpus/lobster2/codecontests-1455-g-forbidden-value-lobster.base/NOTICE.md
---
tier: pro
PATHS: main.lobster
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lobster2 source=codecontests/1455-g-forbidden-value kind=spec-impl

# Forbidden Value (Lobster)

Polycarp is editing a complicated computer program. First, variable x is declared and assigned to 0. Then there are instructions of two types: 

  1. set y v — assign x a value y or spend v burles to remove that instruction (thus, not reassign x); 
  2. if y ... end block — execute instructions inside the if block if the value of x is y and ignore the block otherwise. 



if blocks can contain set instructions and other if blocks inside them.

However, when the value of x gets assigned to s, the computer breaks and immediately catches fire. Polycarp wants to prevent that from happening and spend as few burles as possible.

What is the minimum amount of burles he can spend on removing set instructions to never assign x to s?

Input

The first line contains two integers n and s (1 ≤ n ≤ 2 ⋅ 10^5, 1 ≤ s ≤ 2 ⋅ 10^5) — the number of lines in the program and the forbidden value of x.

The following n lines describe the program. Each line is one of three types: 

  1. set y v (0 ≤ y ≤ 2 ⋅ 10^5, 1 ≤ v ≤ 10^9); 
  2. if y (0 ≤ y ≤ 2 ⋅ 10^5); 
  3. end. 



Each if instruction is matched by an end instruction. Each end instruction has an if instruction to match.

Output

Print a single integer — the minimum amount of burles Polycarp can spend on removing set instructions to never assign x to s.

Examples

Input


5 1
set 1 10
set 2 15
if 2
set 1 7
end


Output


17


Input


7 2
set 3 4
if 3
set 10 4
set 2 7
set 10 1
end
set 4 2


Output


4


Input


9 200
if 0
set 5 5
if 5
set 100 13
end
if 100
set 200 1
end
end


Output


1


Input


1 10
set 1 15


Output


0

## Interface

Write the whole Lobster program in `main.lobster`. Read the input from standard input. Print the answer to standard output. The judge compares whitespace-separated tokens. Use only the standard library. Edit only the file listed in PATHS.

## Checking

Run `python3 tests/check.py` to check the published examples.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1455/G), via codeforces-or-description2code. See `NOTICE.md`.
