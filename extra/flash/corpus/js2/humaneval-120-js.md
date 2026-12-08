---
family: corpus
slot: humaneval-120-js
language: js2
corpus_language: js
revision: 1
base: 6fba76cf03149359837c09ca0d96fc6b7f2b04d5
base_files_sha256: 9bf4daad628345c8fef0f77be4d4833adfd6ac7f7134d9cff5d06445ba82ca4d
cases_sha256: b9e06ed708abdd66431fb9237bba9b3a9eb45a7e2d573d5e2d4da5d59c67b1a9
owned: solution.js
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/js2/humaneval-120-js.base/NOTICE.md
---
tier: flash
PATHS: solution.js
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=js2 source=humaneval/120 kind=spec-impl

# maximum (JavaScript)

## The task

Given an array arr of integers and a nonnegative integer k, return a sorted list 
of length k with the maximum k numbers in arr.

Example 1:

    Input: arr = [-3, -4, 5], k = 3
    Output: [-4, -3, 5]

Example 2:

    Input: arr = [4, -4, 4], k = 2
    Output: [4, 4]

Example 3:

    Input: arr = [-3, 2, 1, 2, -1, -2, 1], k = 1
    Output: [2]

Note:
    1. The length of the array will be in the range of [1, 1000].
    2. The elements in the array will be in the range of [-1000, 1000].
    3. 0 <= k <= len(arr)

## Interface

Implement these CommonJS exports in `solution.js` (Node.js 26, no packages).

- `maximum(arr: list<int>, k: int) -> list<int>`

Use bigint for every signed 64-bit int (e.g. 1n), Number for finite floats, boolean and string for their scalar types. Lists and fixed-length tuples use Array, sets use Set, and string-keyed maps use Map. An empty optional is null.
Return your result synchronously. Keep standard output free of diagnostics.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.cjs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/120` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
