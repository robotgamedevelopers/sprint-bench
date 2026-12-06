---
family: corpus
slot: mbpp-71-js
language: js2
corpus_language: js
revision: 1
base: 554bea9c336090e7fff2a6eb3194ae04d8fe2c3c
base_files_sha256: a6c2603d1b96bf25d8d4d1e13f0293f8bb8bae5ca892ceb76b4c896e57a22b0a
cases_sha256: ff02ae8baf02a07175158321f91214732d0ee76a3474e15eae5aa96a1270b22d
owned: solution.js
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/js2/mbpp-71-js.base/NOTICE.md
---
tier: flash
PATHS: solution.js
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=js2 source=mbpp/71 kind=spec-impl

# comb sort (JavaScript)

## The task

Write a function to sort a list of elements.

## Interface

Implement these CommonJS exports in `solution.js` (Node.js 26, no packages).

- `comb_sort(nums: list<int>) -> list<int>`

Use bigint for every signed 64-bit int (e.g. 1n), Number for finite floats, boolean and string for their scalar types. Lists and fixed-length tuples use Array, sets use Set, and string-keyed maps use Map. An empty optional is null.
Return your result synchronously. Keep standard output free of diagnostics.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.cjs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/71` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
