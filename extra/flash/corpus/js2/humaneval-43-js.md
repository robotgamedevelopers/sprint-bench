---
family: corpus
slot: humaneval-43-js
language: js2
corpus_language: js
revision: 1
base: 052007d13ff00eed701e0e17093ec020e39011fe
base_files_sha256: 3512801808e55fe6c6539e87ae2a8b7dc597f1c0bf8e404b0ce6d4d4a86269cd
cases_sha256: 6757b2d227c5f94160c803e39215de51a686c6ca566363bca063f3d886fa07bd
owned: solution.js
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/js2/humaneval-43-js.base/NOTICE.md
---
tier: flash
PATHS: solution.js
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=js2 source=humaneval/43 kind=spec-impl

# pairs sum to zero (JavaScript)

## The task

pairs_sum_to_zero takes a list of integers as an input.
it returns True if there are two distinct elements in the list that
sum to zero, and False otherwise.
>>> pairs_sum_to_zero([1, 3, 5, 0])
False
>>> pairs_sum_to_zero([1, 3, -2, 1])
False
>>> pairs_sum_to_zero([1, 2, 3, 7])
False
>>> pairs_sum_to_zero([2, 4, -5, 3, 5, 7])
True
>>> pairs_sum_to_zero([1])
False

## Interface

Implement these CommonJS exports in `solution.js` (Node.js 26, no packages).

- `pairs_sum_to_zero(l: list<int>) -> bool`

Use bigint for every signed 64-bit int (e.g. 1n), Number for finite floats, boolean and string for their scalar types. Lists and fixed-length tuples use Array, sets use Set, and string-keyed maps use Map. An empty optional is null.
Return your result synchronously. Keep standard output free of diagnostics.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.cjs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/43` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
