---
family: corpus
slot: humaneval-14-js
language: js2
corpus_language: js
revision: 1
base: 1f327b49167f2e813f48c81011f1f42c8b47de26
base_files_sha256: 1589c70c0619a7d447a7bbc0d5e477af6226b063a1b92f0f5d457be55c056173
cases_sha256: 96b17fcaa0a09085f18f13623fdb70dc3d80f08aee3c42c34d3324b660e7a904
owned: solution.js
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/js2/humaneval-14-js.base/NOTICE.md
---
tier: flash
PATHS: solution.js
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=js2 source=humaneval/14 kind=spec-impl

# all prefixes (JavaScript)

## The task

Return all nonempty prefixes of the input string, from shortest to longest. Each successive prefix adds one Unicode code point. The empty string has no nonempty prefix.
>>> all_prefixes('abc')
['a', 'ab', 'abc']

## Interface

Implement these CommonJS exports in `solution.js` (Node.js 26, no packages).

- `all_prefixes(string: string) -> list<string>`

Use bigint for every signed 64-bit int (e.g. 1n), Number for finite floats, boolean and string for their scalar types. Lists and fixed-length tuples use Array, sets use Set, and string-keyed maps use Map. An empty optional is null.
Return your result synchronously. Keep standard output free of diagnostics.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.cjs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/14` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
