---
family: corpus
slot: mbpp-103-js
language: js2
corpus_language: js
revision: 1
base: d8e5a6c62be0d69f048b5c75a9390cde0d1b8ffc
base_files_sha256: d5bad9ab98b32429c9af39176041ac2a7e4c09a755ce9508e8902f0d7959f39d
cases_sha256: a69285a3a2ce36e8b2e39a5fc620392690b67fc1541b5df343616c84e0b16a4c
owned: solution.js
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/js2/mbpp-103-js.base/NOTICE.md
---
tier: flash
PATHS: solution.js
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=js2 source=mbpp/103 kind=spec-impl

# eulerian num (JavaScript)

## The task

Return the Eulerian number A(n,m) for nonnegative integers. Use A(0,m)=0 for all m, including m=0. For positive n, return 1 if m=0 and 0 if m>=n. For 0<m<n, count permutations of n distinct values with exactly m ascents.

## Interface

Implement these CommonJS exports in `solution.js` (Node.js 26, no packages).

- `eulerian_num(n: int, m: int) -> int`

Use bigint for every signed 64-bit int (e.g. 1n), Number for finite floats, boolean and string for their scalar types. Lists and fixed-length tuples use Array, sets use Set, and string-keyed maps use Map. An empty optional is null.
Return your result synchronously. Keep standard output free of diagnostics.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.cjs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/103` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
