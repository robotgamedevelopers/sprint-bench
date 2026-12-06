<!-- canary: sprint-corpus-e68159ed-d368-4cc2-9173-afb2c6313e5b -->
# Notice

The problem statement and the public cases of this card are adapted from Sprint Bench original mathematics (https://github.com/mas-bandwidth/sprint-bench), `sprint-math/matching-barrier` at `d192d6152f71b6822748d5bd69b91eabec96c1808f66b1aa0c34abe4be2272cb`.

Copyright: Sprint Bench contributors. Original problem, examples and checking code. Mathematical background: Jack Edmonds, Paths, Trees, and Flowers (1965), doi:10.4153/CJM-1965-045-4; Tutte–Berge matching min–max theorem.

Licence: AGPL-3.0-or-later

> Sprint Bench contributors. Original problem, examples and checking code. Mathematical background: Jack Edmonds, Paths, Trees, and Flowers (1965), doi:10.4153/CJM-1965-045-4; Tutte–Berge matching min–max theorem.
>
> Licensed under the GNU Affero General Public License, version 3 or (at your
> option) any later version, https://www.gnu.org/licenses/agpl-3.0.html.

The rest of this tree is part of sprint-corpus, AGPL-3.0-or-later.

## Vendored Go modules

The card's Starlark host (`tests/gate/`) builds offline from the Go modules in `tests/gate/vendor/` (`GOFLAGS=-mod=vendor`). Only the files compiled for linux and darwin on amd64 and arm64 are kept. Each source file there gains one leading canary comment and is otherwise unchanged.

- `go.starlark.net` `v0.0.0-20261021141710-4f4267fb140d`: Copyright (c) 2017 The Bazel Authors. Licence: BSD-3-Clause; the full text is in `tests/gate/vendor/go.starlark.net/` (LICENSE).
- `golang.org/x/sys` `v0.42.0`: Copyright 2009 The Go Authors. Licence: BSD-3-Clause, with Google's additional patent grant; the full text is in `tests/gate/vendor/golang.org/x/sys/` (LICENSE and PATENTS).
