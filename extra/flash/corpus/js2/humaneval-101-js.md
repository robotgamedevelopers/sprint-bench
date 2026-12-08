---
family: corpus
slot: humaneval-101-js
language: js2
corpus_language: js
revision: 1
base: 47bca81299002c6c71501813dd780e937247a065
base_files_sha256: d5cfdb449ef0fed6be586947df5debfe64b6ee26e6fdc68bd7a521f67fa4455a
cases_sha256: 6c6ee6c180fede878a4c34a781a6c1392e3c455510c7d1fbcf2b3e8e2211c00a
owned: solution.js
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/js2/humaneval-101-js.base/NOTICE.md
---
tier: flash
PATHS: solution.js
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=js2 source=humaneval/101 kind=spec-impl

# words string (JavaScript)

## The task

Split the string on commas and ASCII whitespace, discarding empty fields. Preserve each word as written and its input order.

## Interface

Implement these CommonJS exports in `solution.js` (Node.js 26, no packages).

- `words_string(s: string) -> list<string>`

Use bigint for every signed 64-bit int (e.g. 1n), Number for finite floats, boolean and string for their scalar types. Lists and fixed-length tuples use Array, sets use Set, and string-keyed maps use Map. An empty optional is null.
Return your result synchronously. Keep standard output free of diagnostics.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.cjs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/101` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
