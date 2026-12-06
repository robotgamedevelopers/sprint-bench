---
family: corpus
slot: mbpp-606-odin
language: odin
corpus_language: odin
revision: 1
base: c31597cb9e4ee9b628d104d2d69ca7698e7c5018
base_files_sha256: d34ef705335d2486340376c3fb4bfbec13eb563d50a4bd5628413404cd4179f9
cases_sha256: 120b4c1cf9dd82b927c76b4c5294178928ffbb97ab81dd5c7646aa5445a38143
owned: solution/solution.odin
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/odin/mbpp-606-odin.base/NOTICE.md
---
tier: flash
PATHS: solution/solution.odin
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=odin source=mbpp/606 kind=spec-impl

# radian degree (Odin)

## The task

Write a function to convert degrees to radians.

## Interface

Implement these procedures in `solution/solution.odin`, package `solution`,
using Odin dev-2026-11 or newer and its standard library.

```odin
radian_degree :: proc(degree: i64) -> f64
// Input strings for this procedure are ASCII.
```

Integers are signed 64-bit. Lists and sets use slices. Set members must be unique. optional values use the built-in Maybe(T) union (nil means absent).
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (driver_gate/main.odin) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/606` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
