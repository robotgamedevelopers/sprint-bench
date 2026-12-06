<!-- canary: sprint-corpus-14b74c47-a352-4b2b-920c-e4ac82500709 -->
# Notice

Licence: AGPL-3.0-or-later

Original Sprint Bench brief, interface, examples and test cases.
Algorithmic source: Codeforces 1154F, https://codeforces.com/problemset/problem/1154/F (published problem rating 2100).

The corpus runtime and starter tree are distributed with Sprint Bench.

## Vendored Go modules

The card's Starlark host (`tests/gate/`) builds offline from the Go modules in `tests/gate/vendor/` (`GOFLAGS=-mod=vendor`). Only the files compiled for linux and darwin on amd64 and arm64 are kept. Each source file there gains one leading canary comment and is otherwise unchanged.

- `go.starlark.net` `v0.0.0-20261021141710-4f4267fb140d`: Copyright (c) 2017 The Bazel Authors. Licence: BSD-3-Clause; the full text is in `tests/gate/vendor/go.starlark.net/` (LICENSE).
- `golang.org/x/sys` `v0.42.0`: Copyright 2009 The Go Authors. Licence: BSD-3-Clause, with Google's additional patent grant; the full text is in `tests/gate/vendor/golang.org/x/sys/` (LICENSE and PATENTS).
