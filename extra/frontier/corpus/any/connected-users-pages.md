---
family: corpus
slot: connected-users-pages
language: any
corpus_language: any
revision: 2
base: 55a4e414b2d4821c1ee1a727484294ea8919d189
base_files_sha256: 52e12dab98721897a2501877f0a04bd3712e379673d0b10afbddfb9369765b87
cases_sha256: 6c24b07f8ad264f703163440533eb80057376d2462102ce4ffe567997d6d6d0c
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

Track up to 10,000,000 connected users. User IDs are random unsigned 64-bit values. The heavy fixture generates distinct pseudorandom IDs across that range. Each heartbeat carries an ID and a score from 0 to 1000 inclusive. A user normally sends one heartbeat every 10 seconds. Users may skip heartbeats, go silent or reconnect with a new score. Their latest accepted heartbeat supplies their score. A user expires after 60 seconds of silence. At the exact 60,000 ms boundary, either expiry on that millisecond or expiry on the next millisecond is accepted for the entire snapshot.

Answer both the connected-user count and any requested zero-based page of the leaderboard. Sort connected users by descending score and ascending unsigned ID. Page `n` contains ranks `1000n` through `1000n+999`, counting from zero. A partial last page contains all remaining entries. Pages past the end are empty.

## Freshness and latency

Each complete answer must equal a single snapshot at an integer millisecond. For a query stamped T with end-to-end delay D, choose a snapshot between T + D − 1,000 ms and T inclusive. Thus a response delivered 12 ms after its query may use at most 988 ms of history before T. Requests sharing a millisecond are applied in input order, after simultaneous expiries. A snapshot can follow any prefix of those requests. Each query may use its own snapshot.

The service supports up to 10,000,000 simultaneously connected users as identities join, leave and return over its lifetime. The 72-second heavy fixture uses 10,000,000 distinct identities and sends at most 1,000 heartbeat requests per millisecond (1,000,000 per second). It returns 745 answers, including 165 counts and 580 pages. Up to eight queries can arrive together (one count and up to seven pages), and distinct arrivals may be only 1 ms apart. Any rolling 1,000 ms interval contains at most 59 queries, nine counts and 50 pages. Queries include full, partial and empty pages across the leaderboard.

On the heavy workload, p95 end-to-end delay must be at most 10 ms and every answer must arrive within 30 ms. Compute p95 separately for each run by sorting all 745 response delays and taking rank 708, counting from one (nearest rank, ceiling of 0.95 times the sample count). Count and page distributions are reported separately for diagnosis. All smaller scenarios require complete answers within one second and use the same freshness rule.

Timing starts at the scheduled arrival of the group and stops after the client receives the newline and decodes the response. All members of a burst share that arrival. They are sent one at a time, so later members pay for earlier responses. During the initial ten-second fill, ingest adds no queue debt. Thereafter, the client carries the previous group's final delay, adds the time to feed the intervening heartbeats, subtracts the simulated gap and floors the result at zero. This debt plus elapsed time in the current group is each query's delay. The fixture generator and the correctness oracle run outside the measured intervals. The referee compares nanosecond measurements before rounding for display.

A scored trial runs the seven fixed-seed scenarios once, with a fresh process for each, on an exclusively reserved benchmark host. All seven must pass in that trial. Independent calibration repeats use the same schedule and hardware; measured delays are evaluated separately for each trial.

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
