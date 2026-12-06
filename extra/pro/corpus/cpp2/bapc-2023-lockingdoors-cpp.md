---
family: corpus
slot: bapc-2023-lockingdoors-cpp
language: cpp2
corpus_language: cpp
revision: 1
base: 4fe85faefc3d9e6888340c7e67f0c3be50c35fef
base_files_sha256: 2ab97db169f5841e41421f9d3762766542de1389a255f2890064696211a261ed
cases_sha256: c2b7724227077f04cc2bb2959fd372a3d0cef68496d14187034c03835e0ec873
owned: main.cpp
licence: CC-BY-SA-4.0
notice: extra/pro/corpus/cpp2/bapc-2023-lockingdoors-cpp.base/NOTICE.md
---
tier: pro
PATHS: main.cpp
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=cpp2 source=bapc/2023-lockingdoors kind=spec-impl

# Locking Doors (C++)

## The task

*[Figure omitted: Locking the door,
possible from one side only.

CC BY 2.0 by Marco Verch on [Flickr](https://www.flickr.com/photos/30478819@N08/48245774431)]*

You just started a new job at a shopping mall, and as it goes, you got the
shittiest task of all: closing down at night.
The mall consists of many rooms (which can be shops, hallways, or other public spaces)
with open doors between them that must be closed.
You can walk through a door both ways if it is open, but annoyingly, each door
can only be locked from one of the two rooms it connects.

Your supervisor already locked the main entrance of the shopping mall,
and left you inside with the task to lock all the doors.
In order to do so, you may request additional exits to be installed in some of the rooms.
If a room has an exit, then you are able to enter or leave the shopping mall through that room.

What is the minimal number of exits you need to request in order for it to be possible to lock all the doors and then leave the building?

### Input

The input consists of:

- One line with two integers $n$ and $m$ ($2\leq n \leq 10^5$, $1\leq m \leq 10^6$), the number of rooms and doors, respectively.

- Then follow $m$ lines, each containing two distinct integers $a$ and $b$ ($1 \leq a,b \leq n$, $a \neq b$),
indicating a door connecting rooms $a$ and $b$ which can only be locked from room
$a$.

You may assume that all ordered pairs $(a,b)$ are distinct and that you can
walk from any room in the mall to any other room if all the doors are open.

### Output

Output the minimal number of exits that need to be installed.

## Interface

Write the whole program in `main.cpp` (C++20 (c++ -std=c++20), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 5000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from BAPC `lockingdoors` at `sha256:6387d` (CC-BY-SA-4.0, "Locking Doors" by Jorke de Vlas and Mike de Vries, BAPC 2023; rights holder: Jorke de Vlas and Mike de Vries; licence CC-BY-SA-4.0 (problem.yaml license: 'cc by-sa')); see `NOTICE.md`.
