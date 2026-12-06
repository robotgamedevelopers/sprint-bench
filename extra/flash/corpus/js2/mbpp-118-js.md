---
family: corpus
slot: mbpp-118-js
language: js2
corpus_language: js
revision: 1
base: dbbf1cee76618553cf05ce1dd927059e5be7fbab
base_files_sha256: e5f5fc1dd2129813bfe0b944213dc2af280bab1d0ad5212e5151ddca448492cc
cases_sha256: bdc157a8d73517a5fd201d994e5a0c1442959caac7a7a5a14818330a05b3584e
owned: solution.js
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/js2/mbpp-118-js.base/NOTICE.md
---
tier: flash
PATHS: solution.js
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=js2 source=mbpp/118 kind=spec-impl

# string to list (JavaScript)

## The task

Write a function to convert a string to a list of strings split on the space character.

## Interface

Implement these CommonJS exports in `solution.js` (Node.js 26, no packages).

- `string_to_list(string: string) -> list<string>`

Use bigint for every signed 64-bit int (e.g. 1n), Number for finite floats, boolean and string for their scalar types. Lists and fixed-length tuples use Array, sets use Set, and string-keyed maps use Map. An empty optional is null.
Return your result synchronously. Keep standard output free of diagnostics.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.cjs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/118` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
