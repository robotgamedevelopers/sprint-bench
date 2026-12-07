---
family: corpus
slot: codecontests-1216-f-wi-fi-moo
language: moo2
corpus_language: moo
revision: 1
base: 079350574e16e1dae4f91be9c6b355803b4c2e83
base_files_sha256: e9909ae5c424e8f1a8c42e79c6f22dae298bdfc50da95aa47059105f6cb83b0d
cases_sha256: fb2fac8c64a0f1a4aa915aaeb90628431c66b0bf5690b329e2104cd0be056c68
owned: main.moo
licence: CC-BY-4.0
notice: extra/reserve/corpus/moo2/codecontests-1216-f-wi-fi-moo.base/NOTICE.md
---
tier: heavy
PATHS: main.moo
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=moo2 source=codecontests/1216-f-wi-fi kind=spec-impl

# Wi-Fi (Moo)

You work as a system administrator in a dormitory, which has n rooms one after another along a straight hallway. Rooms are numbered from 1 to n.

You have to connect all n rooms to the Internet.

You can connect each room to the Internet directly, the cost of such connection for the i-th room is i coins. 

Some rooms also have a spot for a router. The cost of placing a router in the i-th room is also i coins. You cannot place a router in a room which does not have a spot for it. When you place a router in the room i, you connect all rooms with the numbers from max(1,~i - k) to min(n,~i + k) inclusive to the Internet, where k is the range of router. The value of k is the same for all routers. 

Calculate the minimum total cost of connecting all n rooms to the Internet. You can assume that the number of rooms which have a spot for a router is not greater than the number of routers you have.

Input

The first line of the input contains two integers n and k (1 ≤ n, k ≤ 2 ⋅ 10^5) — the number of rooms and the range of each router.

The second line of the input contains one string s of length n, consisting only of zeros and ones. If the i-th character of the string equals to '1' then there is a spot for a router in the i-th room. If the i-th character of the string equals to '0' then you cannot place a router in the i-th room.

Output

Print one integer — the minimum total cost of connecting all n rooms to the Internet.

Examples

Input


5 2
00100


Output


3


Input


6 1
000000


Output


21


Input


4 1
0011


Output


4


Input


12 6
000010000100


Output


15

Note

In the first example it is enough to place the router in the room 3, then all rooms will be connected to the Internet. The total cost of connection is 3.

In the second example you can place routers nowhere, so you need to connect all rooms directly. Thus, the total cost of connection of all rooms is 1 + 2 + 3 + 4 + 5 + 6 = 21.

In the third example you need to connect the room 1 directly and place the router in the room 3. Thus, the total cost of connection of all rooms is 1 + 3 = 4.

In the fourth example you need to place routers in rooms 5 and 10. Then all rooms will be connected to the Internet. The total cost of connection is 5 + 10 = 15.

## Interface

Write the whole Moo program in `main.moo`. It receives the complete input as one program vararg containing lower-case hexadecimal bytes. Print the answer to standard output. The judge compares whitespace-separated tokens. Use only the standard library. Edit only the file listed in PATHS.

## Checking

Run `python3 tests/check.py` to check the published examples.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1216/F), via codeforces-or-description2code. See `NOTICE.md`.
