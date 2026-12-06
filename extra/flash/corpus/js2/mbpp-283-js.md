---
family: corpus
slot: mbpp-283-js
language: js2
corpus_language: js
revision: 1
base: d09be85d709c6a600430156ea5fb645979922e42
base_files_sha256: 46ec924c3c3ff50b557322d0461ef6a0c66f1fda883c4dab4d986c091621ff6d
cases_sha256: 3c0bd2f7ffa1b468d6ff52b0b38e04d56c553d7f50d5486e4fd1b8d87c92c2d3
owned: solution.js
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/js2/mbpp-283-js.base/NOTICE.md
---
tier: flash
PATHS: solution.js
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=js2 source=mbpp/283 kind=spec-impl

# validate (JavaScript)

## The task

For each decimal digit in the nonnegative integer, its frequency must be at most its numeric value. Return whether every digit satisfies the condition.

## Interface

Implement these CommonJS exports in `solution.js` (Node.js 26, no packages).

- `validate(n: int) -> bool`

Use bigint for every signed 64-bit int (e.g. 1n), Number for finite floats, boolean and string for their scalar types. Lists and fixed-length tuples use Array, sets use Set, and string-keyed maps use Map. An empty optional is null.
Return your result synchronously. Keep standard output free of diagnostics.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.cjs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/283` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
