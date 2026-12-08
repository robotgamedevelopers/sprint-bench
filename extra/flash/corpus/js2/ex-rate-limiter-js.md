---
family: corpus
slot: ex-rate-limiter-js
language: js2
corpus_language: js
revision: 1
base: 2d645b69afb5ee50b6d19dd82f95b0f6142a4e5a
base_files_sha256: 9fed0aa054ff5b467d4fe8b468471c2b6aaf7dffc1eb12b95535edc8bdfa9730
cases_sha256: bc7908f7dc5f4b79265567469cd0804e029199c48a9e902f8df74fc1831ef212
owned: solution.js
licence: MIT
notice: extra/flash/corpus/js2/ex-rate-limiter-js.base/NOTICE.md
---
tier: flash
PATHS: solution.js
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=js2 source=exercism/rate-limiter kind=spec-impl

# Rate Limiter (JavaScript)

## The task

### Instructions

Your task is to build a fixed-window rate limiter.

Imagine a single server connected to one or more clients.
A client sends a request, the server does some work, and returns a response.
But processing takes time.
If a client sends too many requests too quickly, the server can become overwhelmed: everything slows down or fails.

A rate limiter is a small component that decides whether to allow or reject a request based on how frequently that client has been making requests.
Different strategies exist; in this exercise you'll implement a fixed-window rate limiter.

Fixed-window rate limiting groups time into equal-length windows (for example, every 10 seconds) and allows up to a certain number of requests within each window for each client.
Once the window resets, the allowance refreshes for the next window.
Each client is tracked separately, so another client can make requests within that same period.

For example, consider a rate limiter configured to limit 2 requests per 10 seconds per client.
Let's say a client sends a request:

- Being its first request, the request is permitted.
- A second request within 10 seconds after the first one is also permitted.
- However, further requests after that would be denied _until_ at least 10 seconds has elapsed since the first request.
- If a second client sends its first request within 10 seconds of the first client's first request, it would also be permitted, _regardless_ of whether the first client has sent a second request.

### Interface

Write a function `allow_requests(limit, window, times, clients)` that replays a sequence of requests and returns, for each request in order, `true` if it is allowed and `false` if it is denied.

- `limit` (at least 1) is the number of requests allowed per client per window; `window` (at least 1) is the window length in time units.
- Request `i` is made by the client named `clients[i]` at time `times[i]`; the times are non-decreasing integers and the two lists have the same length.
- A client's window starts at its first request. A request at time `t` falls in the client's current window if `t < start + window`; a request at `t >= start + window` starts a new window at `t` with a fresh allowance.
- A denied request still counts as a request for window purposes but does not use up allowance.

## Interface

Implement these CommonJS exports in `solution.js` (Node.js 26, no packages).

- `allow_requests(limit: int, window: int, times: list<int>, clients: list<string>) -> list<bool>` — request i is made by clients[i] at time times[i] (times are non-decreasing; times and clients have equal length); limit >= 1 requests are allowed per client per window of length window >= 1, the window anchored at the client's first request and re-anchored at the first request made at or after its end; returns, per request in order, whether it is allowed

Use bigint for every signed 64-bit int (e.g. 1n), Number for finite floats, boolean and string for their scalar types. Lists and fixed-length tuples use Array, sets use Set, and string-keyed maps use Map. An empty optional is null.
Return your result synchronously. Keep standard output free of diagnostics.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.cjs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/java `exercises/practice/rate-limiter` at `d3f1c15fa3d0` (MIT, Copyright (c) 2021 Exercism (MIT)); see `NOTICE.md`.
