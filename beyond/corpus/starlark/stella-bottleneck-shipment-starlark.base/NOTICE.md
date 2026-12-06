<!-- canary: sprint-corpus-6bab6583-97cf-401b-9a78-327c0e01260f -->
# Notice

The problem statement and the public cases of this card are adapted from Sprint Bench original problems (https://github.com/mas-bandwidth/sprint-bench), `stella/bottleneck-shipment` at `c44a6eb9f66723602d75b98946929712af78dec35d9d2114006299c531dec72b`.

Copyright: Stella Codex for Sprint Bench

Licence: AGPL-3.0-or-later

> Stella Codex for Sprint Bench
>
> Licensed under the GNU Affero General Public License, version 3 or (at your
> option) any later version, https://www.gnu.org/licenses/agpl-3.0.html.

The rest of this tree is part of sprint-corpus, AGPL-3.0-or-later.

## Vendored Go modules

The card's Starlark host (`tests/gate/`) builds offline from the Go modules in `tests/gate/vendor/` (`GOFLAGS=-mod=vendor`). Only the files compiled for linux and darwin on amd64 and arm64 are kept. Each source file there gains one leading canary comment and is otherwise unchanged.

- `go.starlark.net` `v0.0.0-20261021141710-4f4267fb140d`: Copyright (c) 2017 The Bazel Authors. Licence: BSD-3-Clause; the full text is in `tests/gate/vendor/go.starlark.net/` (LICENSE).
- `golang.org/x/sys` `v0.42.0`: Copyright 2009 The Go Authors. Licence: BSD-3-Clause, with Google's additional patent grant; the full text is in `tests/gate/vendor/golang.org/x/sys/` (LICENSE and PATENTS).
