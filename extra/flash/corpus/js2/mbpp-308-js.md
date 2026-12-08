---
family: corpus
slot: mbpp-308-js
language: js2
corpus_language: js
revision: 1
base: 907aa4aebf4318c162954d4f8740d6b2fd194186
base_files_sha256: cfbd0a4630ac26b1d6c69cf9433bd1d14c15405352025d0c231a5a1a33043e83
cases_sha256: ee015abe6f994a699882f98f3f60b12840f2ef8879c645a6eb0b18ceead10a5b
owned: solution.js
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/js2/mbpp-308-js.base/NOTICE.md
---
tier: flash
PATHS: solution.js
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=js2 source=mbpp/308 kind=spec-impl

# large product (JavaScript)

## The task

Compute every pairwise product, taking one value from each list. Return up to n products, largest first, retaining duplicates. Return up to `n` products in descending order. Count every pair of positions, one from each list, so equal products can appear more than once.

## Interface

Implement these CommonJS exports in `solution.js` (Node.js 26, no packages).

- `large_product(nums1: list<int>, nums2: list<int>, n: int) -> list<int>`

Use bigint for every signed 64-bit int (e.g. 1n), Number for finite floats, boolean and string for their scalar types. Lists and fixed-length tuples use Array, sets use Set, and string-keyed maps use Map. An empty optional is null.
Return your result synchronously. Keep standard output free of diagnostics.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.cjs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/308` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
