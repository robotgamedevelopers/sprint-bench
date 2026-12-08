---
family: corpus
slot: mbpp-251-js
language: js2
corpus_language: js
revision: 1
base: 564a61109bb1bcc9478aa982f7e170a5eadc3551
base_files_sha256: b068728ea4c251e76e596a56e4c225e90aae0934d07820db897ba44b85047b84
cases_sha256: 44c0b46bbf60b8603b1402e3d8b5b87d6023934111be9a5a1bb2c0e7052d73f3
owned: solution.js
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/js2/mbpp-251-js.base/NOTICE.md
---
tier: flash
PATHS: solution.js
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=js2 source=mbpp/251 kind=spec-impl

# insert element (JavaScript)

## The task

Write a function that takes in a list and an element and inserts the element before each element in the list, and returns the resulting list.

## Interface

Implement these CommonJS exports in `solution.js` (Node.js 26, no packages).

- `insert_element(list1: list<string>, element: string) -> list<string>`

Use bigint for every signed 64-bit int (e.g. 1n), Number for finite floats, boolean and string for their scalar types. Lists and fixed-length tuples use Array, sets use Set, and string-keyed maps use Map. An empty optional is null.
Return your result synchronously. Keep standard output free of diagnostics.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.cjs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/251` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
