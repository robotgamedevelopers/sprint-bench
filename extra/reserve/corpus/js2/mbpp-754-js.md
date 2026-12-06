---
family: corpus
slot: mbpp-754-js
language: js2
corpus_language: js
revision: 1
base: 9958aca80291a0cb5f41254f39b278a0fac18483
base_files_sha256: ba5283ea13fa8789a8ef0bdf4f26462921e92faa93b090ab1d0db87688ddbffd
cases_sha256: e3af7be19ab95e524c91af110caedf91ce62761bdda91ccf9d5e369954472c73
owned: solution.js
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/js2/mbpp-754-js.base/NOTICE.md
---
tier: flash
PATHS: solution.js
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=js2 source=mbpp/754 kind=spec-impl

# extract index list (JavaScript)

## The task

Scan indices in increasing order up to the length of the shortest of the three lists. For each index where all three values agree, append that value to the result. Retain repeated values from different matching indices.

## Interface

Implement these CommonJS exports in `solution.js` (Node.js 26, no packages).

- `extract_index_list(l1: list<int>, l2: list<int>, l3: list<int>) -> list<int>`

Use bigint for every signed 64-bit int (e.g. 1n), Number for finite floats, boolean and string for their scalar types. Lists and fixed-length tuples use Array, sets use Set, and string-keyed maps use Map. An empty optional is null.
Return your result synchronously. Keep standard output free of diagnostics.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.cjs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/754` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
