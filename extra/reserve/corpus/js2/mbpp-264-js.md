---
family: corpus
slot: mbpp-264-js
language: js2
corpus_language: js
revision: 1
base: 8afd179a6a42a436a1833e26fc43e6e6ba129d03
base_files_sha256: 18004d28fa48f5602e0946438689f5ee81716441975ac5ccac0bb1750f27f738
cases_sha256: 6530b3e23bda329d9a0aa28f71f1caa51dc2640fe3df9a1b1b5163ac6d7c74bf
owned: solution.js
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/js2/mbpp-264-js.base/NOTICE.md
---
tier: flash
PATHS: solution.js
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=js2 source=mbpp/264 kind=spec-impl

# dog age (JavaScript)

## The task

The input is a whole age of at least 3 human years. Two human years correspond to 21 dog years. Each additional whole human year contributes four dog years. Return the age in dog years as an integer.

## Interface

Implement these CommonJS exports in `solution.js` (Node.js 26, no packages).

- `dog_age(h_age: int) -> int`

Use bigint for every signed 64-bit int (e.g. 1n), Number for finite floats, boolean and string for their scalar types. Lists and fixed-length tuples use Array, sets use Set, and string-keyed maps use Map. An empty optional is null.
Return your result synchronously. Keep standard output free of diagnostics.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.cjs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/264` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
