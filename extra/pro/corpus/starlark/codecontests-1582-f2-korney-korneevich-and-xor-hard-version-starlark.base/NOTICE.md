<!-- canary: sprint-corpus-05288f0c-8280-476f-9c12-bd7d484682a9 -->
# Notice

The problem statement and the public cases of this card are adapted from deepmind/code_contests (https://huggingface.co/datasets/deepmind/code_contests), `test split, problem 1582_F2. Korney Korneevich and XOR (hard version)` at `802411c3010cb00d1b05bad57ca77365a3c699d6 (parquet, digests in importers/codecontests/receipts/hf-parquet.sha256)`.

Copyright: CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1582/F2), via codeforces-or-description2code.

Licence: CC-BY-4.0

> CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1582/F2), via codeforces-or-description2code.
>
> Licensed under the Creative Commons Attribution 4.0 International licence,
> https://creativecommons.org/licenses/by/4.0/legalcode. This card adapts the
> original (statement reformatted, cases selected and added); no endorsement by
> the licensor is implied. The material is provided as-is, without warranties.

The rest of this tree is part of sprint-corpus, AGPL-3.0-or-later.

## Vendored Go modules

The card's Starlark host (`tests/star/`) builds offline from the Go modules in `tests/star/vendor/` (`GOFLAGS=-mod=vendor`). Only the files compiled for linux and darwin on amd64 and arm64 are kept. Each source file there gains one leading canary comment and is otherwise unchanged.

- `go.starlark.net` `v0.0.0-20261021141710-4f4267fb140d`: Copyright (c) 2017 The Bazel Authors. Licence: BSD-3-Clause; the full text is in `tests/star/vendor/go.starlark.net/` (LICENSE).
- `golang.org/x/sys` `v0.42.0`: Copyright 2009 The Go Authors. Licence: BSD-3-Clause, with Google's additional patent grant; the full text is in `tests/star/vendor/golang.org/x/sys/` (LICENSE and PATENTS).
