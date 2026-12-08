---
family: corpus
slot: connected-users-pages
language: any
corpus_language: any
revision: 1
base: d9789479f183c1a7f84d5e19658479dc3ec55f64
base_files_sha256: 16a72ac917a19acb579df5ac5d29e1de70954c2df08043aa5a0646e9a51e2710
cases_sha256: 5118d3ec544b6330ab753954a24ec5e72a7bfdaedd151f5bf345bfd345b8e2c2
owned: build.sh, run.sh
licence: AGPL-3.0-or-later
notice: extra/frontier/corpus/any/connected-users-pages.base/NOTICE.md
attempt_limit: 2h
---
tier: frontier
PATHS: build.sh, run.sh
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=any source=original/connected-users-pages kind=system

# Connected Users, Sorted Pages

## The task

I have a system where I have millions of users. Each user has an id. Each id is a random uint64. Each user does a request to my backend once every 10 seconds. If I don't see any requests for 60 seconds, they time out. Each request has a number in the range of [0,1000]. Create a system where I can show two things: 1. the total number of connected users, and 2. a web query that returns a sorted list of all users for page n, in order of highest to lowest score, e.g. page 0 would be all the 1000 users, if I had 10M users active. Tie break on the id, lowest to highest id, and the sorting must be stable. Implement this system such that I do these queries with a delay of no more than one second for 10M connected users.

Limits apply on a machine with an AMD EPYC 9124 16-core processor (32 threads), 128 GB of memory, running Ubuntu 26.04 (Linux 7.0).

## Interface

Write the system as a program, in any language installed on the machine. `sh build.sh` builds it and `sh run.sh` starts it. Only `build.sh` and `run.sh` are taken from your work, and they run in a directory that holds nothing else, so `build.sh` must create every other file the program needs.

The program reads calls from standard input, one per line, until the input ends:

```
request <now> <id> <score>
connected <now>
page <now> <n>
```

`request` is one request from user `<id>`; `<score>` is its number. It gets no answer. `connected` is answered with one line: the number of connected users. `page` is answered with one line: the users of page `<n>`, in order, each written `<id>:<score>`, with one space between users; the line is empty when the page has no users. Write each answer to standard output and flush it. Numbers are written in decimal.

`<now>` is the time of the call in milliseconds. It is the only clock: nothing else tells the program the time.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds the program as above and, for each case in `tests/check.json`, starts it afresh, writes the case's calls to it and compares its answers; it prints `RESULT pass <n>/<n>` when every answer is right. A referee with further cases, not in this tree, also scores the work, so implement everything the task asks for, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`. The program may not use the network or the clock. It prints nothing to standard output but the answers; standard error is ignored.

## Source

Written for sprint-bench; see `NOTICE.md`.
