---
family: corpus
slot: codecontests-1392-i-kevin-and-grid-lobster
language: lobster2
corpus_language: lobster
revision: 2
base: e2c7b893eb97a40635062b7323961f6d926944fa
base_files_sha256: 24e7e5a76134d7e3be59ed58c586735a21de11d0ee385aee25acb0fc3f450ae8
cases_sha256: 48676b2dba7ed0caa99649ac93cb698e4cec8676d563ff668ce91a03f5f7730f
owned: main.lobster
licence: CC-BY-4.0
notice: extra/heavy/corpus/lobster2/codecontests-1392-i-kevin-and-grid-lobster.base/NOTICE.md
---
tier: pro
PATHS: main.lobster
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lobster2 source=codecontests/1392-i-kevin-and-grid kind=spec-impl

# Kevin and Grid (Lobster)

As Kevin is in BigMan's house, suddenly a trap sends him onto a grid with n rows and m columns.

BigMan's trap is configured by two arrays: an array a_1,a_2,…,a_n and an array b_1,b_2,…,b_m.

In the i-th row there is a heater which heats the row by a_i degrees, and in the j-th column there is a heater which heats the column by b_j degrees, so that the temperature of cell (i,j) is a_i+b_j.

Fortunately, Kevin has a suit with one parameter x and two modes:

  * heat resistance. In this mode suit can stand all temperatures greater or equal to x, but freezes as soon as reaches a cell with temperature less than x. 
  * cold resistance. In this mode suit can stand all temperatures less than x, but will burn as soon as reaches a cell with temperature at least x.



Once Kevin lands on a cell the suit automatically turns to cold resistance mode if the cell has temperature less than x, or to heat resistance mode otherwise, and cannot change after that.

We say that two cells are adjacent if they share an edge.

Let a path be a sequence c_1,c_2,…,c_k of cells such that c_i and c_{i+1} are adjacent for 1 ≤ i ≤ k-1.

We say that two cells are connected if there is a path between the two cells consisting only of cells that Kevin can step on.

A connected component is a maximal set of pairwise connected cells.

We say that a connected component is good if Kevin can escape the grid starting from it — when it contains at least one border cell of the grid, and that it's bad otherwise.

To evaluate the situation, Kevin gives a score of 1 to each good component and a score of 2 for each bad component.

The final score will be the difference between the total score of components with temperatures bigger than or equal to x and the score of components with temperatures smaller than x.

There are q possible values of x that Kevin can use, and for each of them Kevin wants to know the final score.

Help Kevin defeat BigMan!

Input

The first line contains three integers n,m,q (1 ≤ n,m,q ≤ 10^5) – the number of rows, columns, and the number of possible values for x respectively.

The second line contains n integers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 10^5).

The third line contains m integers b_1, b_2, ..., b_m (1 ≤ b_i ≤ 10^5).

Each of the next q lines contains one integer x (1 ≤ x ≤ 2 ⋅ 10^5).

Output

Output q lines, in the i-th line output the answer for the i-th possible value of x from the input.

Examples

Input


5 5 1
1 3 2 3 1
1 3 2 3 1
5


Output


-1


Input


3 3 2
1 2 2
2 1 2
3
4


Output


0
1

Note

In the first example, the score for components with temperature smaller than 5 is 1+2, and the score for components with temperature at least 5 is 2. Thus, the final score is 2-3=-1.

## Interface

Write the whole Lobster program in `main.lobster`. Read the input from standard input. Print the answer to standard output. The judge compares whitespace-separated tokens. Use only the standard library. Edit only the file listed in PATHS.

The starter supplies `read_input_line()` for each logical row of Input. It joins the runtime’s 999-byte fragments, including an exact-length final fragment, and removes the line ending. Use the input grammar to determine how many rows to read. Print long sequences in separate calls or raise `set_print_length` before printing a single string longer than 100,000 bytes. The supplied starter can be exercised before editing with `python3 tests/check_starter_input.py`.

## Checking

Run `python3 tests/check.py` to check the published examples.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1392/I), via codeforces-or-description2code. See `NOTICE.md`.
