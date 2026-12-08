---
family: corpus
slot: humaneval-157-js
language: js2
corpus_language: js
revision: 1
base: 4c67ede1cfb11b8ded88e4b7e4209a145c1578bf
base_files_sha256: bc52d5c721dec14cd31d0181678b1a3bb99e7e62fe479c0bb1d53e99c22c8bc2
cases_sha256: 403ba3cd73da8b47228e252c8a80b668fc60874fbe9f655381fea1ef920c94c6
owned: solution.js
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/js2/humaneval-157-js.base/NOTICE.md
---
tier: flash
PATHS: solution.js
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=js2 source=humaneval/157 kind=spec-impl

# right angle triangle (JavaScript)

## The task

Return whether any side can be the hypotenuse of a right triangle with the supplied positive integer side lengths.

## Interface

Implement these CommonJS exports in `solution.js` (Node.js 26, no packages).

- `right_angle_triangle(a: int, b: int, c: int) -> bool`

Use bigint for every signed 64-bit int (e.g. 1n), Number for finite floats, boolean and string for their scalar types. Lists and fixed-length tuples use Array, sets use Set, and string-keyed maps use Map. An empty optional is null.
Return your result synchronously. Keep standard output free of diagnostics.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.cjs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/157` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
