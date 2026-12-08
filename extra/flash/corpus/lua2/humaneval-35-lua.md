---
family: corpus
slot: humaneval-35-lua
language: lua2
corpus_language: lua
revision: 1
base: 6fe05d0af8b230a9c631a04f68462b544133cbdb
base_files_sha256: fb8156745b3c993ca8ed31c01716397a96d460280bf29c8bced74b9414cbf911
cases_sha256: 0fee17015119818498c46d4a2952c2fb51e893aa5b4ed734d1ce183726d5a51f
owned: 35.lua
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/lua2/humaneval-35-lua.base/NOTICE.md
---
tier: flash
PATHS: 35.lua
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lua2 source=humaneval/35 kind=spec-impl

# max element (Lua)

## The task

Return maximum element in the list.
>>> max_element([1, 2, 3])
3
>>> max_element([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10])
123

## Interface

Return a module table in `35.lua` with the following functions. Call each as a plain function, with positional arguments in the order shown.

- `max_element(l: list<int>) -> int` 

Use Lua 5.4 with 64-bit integers. Strings and map keys are UTF-8. Lists, tuples and sets are dense 1-based sequences; maps are string-keyed tables. An absent optional is nil at the call boundary. Inside a table, use `require("tests.fn_null")` as its absent-value sentinel. Return the value as a single result.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.lua) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/35` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
