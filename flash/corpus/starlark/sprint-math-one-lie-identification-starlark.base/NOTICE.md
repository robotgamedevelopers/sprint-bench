<!-- canary: sprint-corpus-c219e348-37a7-49c9-952d-89efb3915611 -->
# Notice

The problem statement and the public cases of this card are adapted from Sprint Bench original mathematics (https://github.com/mas-bandwidth/sprint-bench), `sprint-math/one-lie-identification` at `f1d04df00fb4b42aa1bc406d75284749b625928b54dfd60177cbd1861ec220ed`.

Copyright: Sprint Bench contributors. Original statement, witness format, examples and checker.

Licence: AGPL-3.0-or-later

> Sprint Bench contributors. Original statement, witness format, examples and checker.
>
> Licensed under the GNU Affero General Public License, version 3 or (at your
> option) any later version, https://www.gnu.org/licenses/agpl-3.0.html.

The rest of this tree is part of sprint-corpus, AGPL-3.0-or-later.

## Vendored Go modules

The card's Starlark host (`tests/gate/`) builds offline from the Go modules in `tests/gate/vendor/` (`GOFLAGS=-mod=vendor`). Only the files compiled for linux and darwin on amd64 and arm64 are kept. Each source file there gains one leading canary comment and is otherwise unchanged.

- `go.starlark.net` `v0.0.0-20261021141710-4f4267fb140d`: Copyright (c) 2017 The Bazel Authors. Licence: BSD-3-Clause; the full text is in `tests/gate/vendor/go.starlark.net/` (LICENSE).
- `golang.org/x/sys` `v0.42.0`: Copyright 2009 The Go Authors. Licence: BSD-3-Clause, with Google's additional patent grant; the full text is in `tests/gate/vendor/golang.org/x/sys/` (LICENSE and PATENTS).
