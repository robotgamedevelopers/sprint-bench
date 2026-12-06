---
family: corpus
slot: mbpp-753-js
language: js2
corpus_language: js
revision: 1
base: 524e76ad5660e4f54b9707c10369117f929ab41b
base_files_sha256: 137bde47e4447ed95a635c899a8b720a265edb62985dd0f15a0cc85e4a01025e
cases_sha256: 7cfb823adf1df976152dbc601fb0f90725b5a58ffa35ec54d3e69f8cce92bdf5
owned: solution.js
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/js2/mbpp-753-js.base/NOTICE.md
---
tier: flash
PATHS: solution.js
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=js2 source=mbpp/753 kind=spec-impl

# min k (JavaScript)

## The task

Return the first k records after stably sorting by the numeric second element. Keep their original order for ties.

## Interface

Implement these CommonJS exports in `solution.js` (Node.js 26, no packages).

- `min_k(test_list: list<tuple<string,int>>, k: int) -> list<tuple<string,int>>`

Use bigint for every signed 64-bit int (e.g. 1n), Number for finite floats, boolean and string for their scalar types. Lists and fixed-length tuples use Array, sets use Set, and string-keyed maps use Map. An empty optional is null.
Return your result synchronously. Keep standard output free of diagnostics.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.cjs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/753` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
