---
family: corpus
slot: mbpp-170-js
language: js2
corpus_language: js
revision: 1
base: adcaf4fd02d67c9b0ca02563089cbdaa8998c6af
base_files_sha256: af4db098d2db434c2bed050da06f6f674574ebb8d3ee294e74522b16fc0f5172
cases_sha256: b800cf1b69fe09b375d3bc11b8fb842514cfa3b51a312fcf04d41449acf4788e
owned: solution.js
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/js2/mbpp-170-js.base/NOTICE.md
---
tier: flash
PATHS: solution.js
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=js2 source=mbpp/170 kind=spec-impl

# sum range list (JavaScript)

## The task

Return the sum from zero-based index m through index n, including both endpoints. Both indices are valid positions in the list. Return 0 if m is greater than n.

## Interface

Implement these CommonJS exports in `solution.js` (Node.js 26, no packages).

- `sum_range_list(list1: list<int>, m: int, n: int) -> int`

Use bigint for every signed 64-bit int (e.g. 1n), Number for finite floats, boolean and string for their scalar types. Lists and fixed-length tuples use Array, sets use Set, and string-keyed maps use Map. An empty optional is null.
Return your result synchronously. Keep standard output free of diagnostics.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.cjs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/170` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
