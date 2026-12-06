---
family: corpus
slot: mbpp-614-js
language: js2
corpus_language: js
revision: 1
base: f320f02eee359d73ff09df109cfeb374f1a33d9b
base_files_sha256: 52ef8c8eda2df74b46bdc45610bedca2e644ed16ec52818162c274ff2a662079
cases_sha256: 13c06cd0b8b766be0c307ca7ad5cbd9b2511b6133bfd744fc9519fa4f9ccd301
owned: solution.js
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/js2/mbpp-614-js.base/NOTICE.md
---
tier: flash
PATHS: solution.js
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=js2 source=mbpp/614 kind=spec-impl

# cummulative sum (JavaScript)

## The task

Return the sum of all numbers in all inner lists.

## Interface

Implement these CommonJS exports in `solution.js` (Node.js 26, no packages).

- `cummulative_sum(test_list: list<list<int>>) -> int`

Use bigint for every signed 64-bit int (e.g. 1n), Number for finite floats, boolean and string for their scalar types. Lists and fixed-length tuples use Array, sets use Set, and string-keyed maps use Map. An empty optional is null.
Return your result synchronously. Keep standard output free of diagnostics.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.cjs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/614` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
