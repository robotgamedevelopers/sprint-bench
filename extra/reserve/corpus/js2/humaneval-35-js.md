---
family: corpus
slot: humaneval-35-js
language: js2
corpus_language: js
revision: 1
base: e1a4ca9f06afa7364cdfb46cf5af1adac15374df
base_files_sha256: cb04deb4eddaa22f96d35a4892fa6ba768b28cacb60f2bcb98b4f2e25498f94e
cases_sha256: c1a2e8492a77f612dd435dc95ce8b316a3a15f6028f599308408c03f9cc65244
owned: solution.js
licence: Apache-2.0 AND MIT
notice: extra/reserve/corpus/js2/humaneval-35-js.base/NOTICE.md
---
tier: flash
PATHS: solution.js
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=js2 source=humaneval/35 kind=spec-impl

# max element (JavaScript)

## The task

Return maximum element in the list.
>>> max_element([1, 2, 3])
3
>>> max_element([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10])
123

## Interface

Implement these CommonJS exports in `solution.js` (Node.js 26, no packages).

- `max_element(l: list<int>) -> int`

Use bigint for every signed 64-bit int (e.g. 1n), Number for finite floats, boolean and string for their scalar types. Lists and fixed-length tuples use Array, sets use Set, and string-keyed maps use Map. An empty optional is null.
Return your result synchronously. Keep standard output free of diagnostics.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.cjs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/35` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
