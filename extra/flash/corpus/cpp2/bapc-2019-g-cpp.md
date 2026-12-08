---
family: corpus
slot: bapc-2019-g-cpp
language: cpp2
corpus_language: cpp
revision: 1
base: 349c2ba1f9aa42734fc320a772943b30e71855a6
base_files_sha256: d8033197aca8e47a8d429cc996647265a51461ea49e3f86f2dbfd007c75334ac
cases_sha256: bdc62400d40730b08fc97c36bbc5dd58d5135939987e1a05d31b640db649dbdd
owned: main.cpp
licence: CC-BY-SA-4.0
notice: extra/flash/corpus/cpp2/bapc-2019-g-cpp.base/NOTICE.md
---
tier: pro
PATHS: main.cpp
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=cpp2 source=bapc/2019-g kind=spec-impl

# Gluttonous Goop (C++)

## The task

As a prominent researcher in the laboratorium for Breathtaking Agriculture through Petri dish
Cultivation, you keep on looking for new organisms that might be the food of the future.
Recently you have discovered a new fungus-type organism that seems
to be nutritious and very efficient in converting energy from food to body mass. You have
placed a small batch surrounded by food in a petri dish and watched it grow for a bit.

However, now that the weekend has arrived, you would rather spend some time with your loved
ones than stare at the contents of this petri dish all the time (even though it
is a *fun guy*).
You cannot leave without taking the necessary precautions. What if the fungus grows too large
and starts eating away at the rest of the laboratory?!

You model the situation as follows: you divide the plane into $1\times
1$-squares, and draw where the fungus currently is. You know that every
time step, if the fungus occupies a square, it will expand to all eight neighbouring
squares (and still occupy the initial square). You know how many time steps you
will be gone for over the weekend, and now you want to know how many squares the fungus will occupy when you get back.

*[Figure omitted: Example of fungus growth: the fungus from sample 2 after 0, 1, 2 time steps. The
middle image corresponds to the correct output for sample 2.]*

**N.B.**: In the input, the fungus will be given on a finite grid, but it
can (and will!) grow beyond these boundaries. The fungus is not so easily contained.

### Input

- First a line containing integers $1 \leq r, c \leq 20$,
and $0 \leq k \leq 10^6$, denoting the
number of rows and columns of the initial grid and the
number of time steps.

- Then follow $r$ lines of $c$ characters, each character
being either ".`' or "#`'. A
"#`' denotes that the fungus is occupying this
square. The fungus need not be connected.

### Output

- Output the number of squares the fungus occupies after $k$ time steps have passed.

## Interface

Write the whole program in `main.cpp` (C++20 (c++ -std=c++20), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from BAPC `G` at `sha256:4207e` (CC-BY-SA-4.0, "Gluttonous Goop" by Mees de Vries, BAPC 2019; rights holder: Mees de Vries; licence CC-BY-SA-4.0 (problem.yaml license: 'cc by-sa')); see `NOTICE.md`.
