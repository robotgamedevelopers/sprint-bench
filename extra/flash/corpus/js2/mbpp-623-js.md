---
family: corpus
slot: mbpp-623-js
language: js2
corpus_language: js
revision: 1
base: 974a487eb53f1a69d7df53aabfdf9ba520481a84
base_files_sha256: f935d408dfe25accb4a4f23da2aa164084c446733cd79303163cfd00b66119f8
cases_sha256: 59335564026df41b7ff7f5ca5bb3db686d8f2d192bba6dbc9cf73a96476adc8a
owned: solution.js
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/js2/mbpp-623-js.base/NOTICE.md
---
tier: flash
PATHS: solution.js
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=js2 source=mbpp/623 kind=spec-impl

# nth nums (JavaScript)

## The task

Write a function to compute the n-th power of each number in a list.

## Interface

Implement these CommonJS exports in `solution.js` (Node.js 26, no packages).

- `nth_nums(nums: list<int>, n: int) -> list<int>`

Use bigint for every signed 64-bit int (e.g. 1n), Number for finite floats, boolean and string for their scalar types. Lists and fixed-length tuples use Array, sets use Set, and string-keyed maps use Map. An empty optional is null.
Return your result synchronously. Keep standard output free of diagnostics.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.cjs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/623` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
