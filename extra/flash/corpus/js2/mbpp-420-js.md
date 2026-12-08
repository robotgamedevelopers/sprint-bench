---
family: corpus
slot: mbpp-420-js
language: js2
corpus_language: js
revision: 1
base: 8e2fc3966b9f0827204b79f5b2b0832e31501d9a
base_files_sha256: 3ecc8a52ec5dc5f433241fda6e927d23d611c4721d211f3b5d54487b866d3e85
cases_sha256: dacf7d965dd51491fd513b45a9648a0ebeb8095c4d82f8090dbab6e9afc8d82a
owned: solution.js
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/js2/mbpp-420-js.base/NOTICE.md
---
tier: flash
PATHS: solution.js
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=js2 source=mbpp/420 kind=spec-impl

# cube Sum (JavaScript)

## The task

Write a function to find the cube sum of first n even natural numbers.

## Interface

Implement these CommonJS exports in `solution.js` (Node.js 26, no packages).

- `cube_sum(n: int) -> int`

Use bigint for every signed 64-bit int (e.g. 1n), Number for finite floats, boolean and string for their scalar types. Lists and fixed-length tuples use Array, sets use Set, and string-keyed maps use Map. An empty optional is null.
Return your result synchronously. Keep standard output free of diagnostics.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.cjs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/420` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
