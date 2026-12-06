---
family: corpus
slot: bapc-2018-hamster-cpp
language: cpp2
corpus_language: cpp
revision: 1
base: 328fec053c805a6f2ceb5e50a07e424685d1f68b
base_files_sha256: c189a7a06b1f2574364d3de6739b6dc79034c0ba335f9215fe350c3b8a9d3193
cases_sha256: e059cda376d40af4a90c3001339d604466b26f200419a847e8324216cc2c242c
owned: main.cpp
licence: CC-BY-SA-4.0
notice: extra/pro/corpus/cpp2/bapc-2018-hamster-cpp.base/NOTICE.md
---
tier: pro
PATHS: main.cpp
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=cpp2 source=bapc/2018-hamster kind=spec-impl

# Harry the Hamster (C++)

## The task

\begin{wrapfigure}{r}{.35\textwidth}

*[Figure omitted]*
\caption{Image via Flickr by Bill McChesney, `bsabarnowl', CC BY 2.0.}

\end{wrapfigure}

Harry the Hamster lives in a giant hamster cage. Inside the cage there is a set of $n$ plastic balls connected by unidirectional hamster tubes of varying lengths. Harry is currently in ball $s$ and his bed is in ball $t$.

Being a simple hamster, Harry's brain halves are not so great at communicating with each other and have a mind of their own. Harry's left brain half, usually being active when Harry is in the hamster wheel, likes running for as long as possible. Harry's right brain half, rarely active at all, would like to go to sleep as soon as possible. Together, Harry's brain halves will be navigating Harry through the maze of tubes, in each ball deciding which of the outgoing tubes to follow.

Harry's brain halves get really tired after making a decision and then need to rest a bit, so they cannot make two decisions in a row. Thus, they make decisions on which tube to take in alternating turns, with the left brain half going first. So starting in ball $s$, Harry's left brain half will decide on a tube to follow, ending in some ball $u$, where Harry's left brain half will rest and Harry's right brain half will pick an outgoing tube, et cetera.

Counterintuitively, the brain halves are familiar with the entire hamster cage
and can plan arbitrarily far ahead. Assuming both brain halves make optimal
decisions, how long will it take for Harry to reach his bed? It is guaranteed
that each ball has at least one outgoing tube, except the ball containing
Harry's bed which has none (there Harry will rest easily). There are no tubes
connecting a ball to itself, but there may be multiple tubes going from one
ball to another.

### Input

- On the first line are four space-separated integers: the number of plastic balls $1 \leq n \leq 10^5$, the number of tubes $0 \leq m \leq 2 \cdot 10^5$, and the locations of Harry and his bed $0 \leq s, t < n$.

- Then $m$ lines follow, each containing three space-separated integers describing a single tube: the ball in which the tube starts $0 \leq a_i < n$, in which it ends $0 \leq b_i < n$ and the time it takes to traverse $1 \leq w_i \leq 10^4$. Note that each tube can only be traversed in one direction.

### Output

Print the time it takes for Harry to reach his bed, or the string `infinity` if Harry is doomed to roam the tubes forever.

## Interface

Write the whole program in `main.cpp` (C++20 (c++ -std=c++20), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from BAPC `hamster` at `sha256:fcf3d` (CC-BY-SA-4.0, "Harry the Hamster" by BAPC jury 2018, BAPC 2018; rights holder: BAPC jury 2018; licence CC-BY-SA-4.0 (problem.yaml license: 'cc by-sa')); see `NOTICE.md`.
