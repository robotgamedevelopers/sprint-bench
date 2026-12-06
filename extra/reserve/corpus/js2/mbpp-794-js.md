---
family: corpus
slot: mbpp-794-js
language: js2
corpus_language: js
revision: 1
base: cc1f49340fb91ec87767784bba71972f86c60f86
base_files_sha256: 53f244212df46d189bc32e77bcf3480e0f40567b156c639336d8c623399354d7
cases_sha256: 438682615774d06b3154689ead2edae0714ffced5511ca4b79ff367e94ad451a
owned: solution.js
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/js2/mbpp-794-js.base/NOTICE.md
---
tier: flash
PATHS: solution.js
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=js2 source=mbpp/794 kind=spec-impl

# text starta endb (JavaScript)

## The task

Write a function that matches a string that has an 'a' followed by anything, ending in 'b'.

## Interface

Implement these CommonJS exports in `solution.js` (Node.js 26, no packages).

- `text_starta_endb(text: string) -> bool`

Use bigint for every signed 64-bit int (e.g. 1n), Number for finite floats, boolean and string for their scalar types. Lists and fixed-length tuples use Array, sets use Set, and string-keyed maps use Map. An empty optional is null.
Return your result synchronously. Keep standard output free of diagnostics.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.cjs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/794` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
