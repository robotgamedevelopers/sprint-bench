<!-- canary: sprint-corpus-0f7ae574-2d9b-41a6-9bb2-0fd3004ded56 -->
# Notice

The problem statement and the public cases of this card are adapted from Sprint Bench original (https://github.com/mas-bandwidth/sprint-bench), `original problem: Coupled Precision` at `aa3c20e877b68960e071db8cda52fb4c4a1a32bc4fb10539ba7b367af50bb223`.

Copyright: Sprint Bench contributors

Licence: AGPL-3.0-or-later

> Sprint Bench contributors
>
> Licensed under the GNU Affero General Public License, version 3 or (at your
> option) any later version, https://www.gnu.org/licenses/agpl-3.0.html.

The rest of this tree is part of sprint-corpus, AGPL-3.0-or-later.

## Vendored Go modules

The card's Starlark host (`tests/star/`) builds offline from the Go modules in `tests/star/vendor/` (`GOFLAGS=-mod=vendor`). Only the files compiled for linux and darwin on amd64 and arm64 are kept. Each source file there gains one leading canary comment and is otherwise unchanged.

- `go.starlark.net` `v0.0.0-20261021141710-4f4267fb140d`: Copyright (c) 2017 The Bazel Authors. Licence: BSD-3-Clause; the full text is in `tests/star/vendor/go.starlark.net/` (LICENSE).
- `golang.org/x/sys` `v0.42.0`: Copyright 2009 The Go Authors. Licence: BSD-3-Clause, with Google's additional patent grant; the full text is in `tests/star/vendor/golang.org/x/sys/` (LICENSE and PATENTS).
