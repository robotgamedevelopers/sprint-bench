---
family: corpus
slot: humaneval-52-lua
language: lua2
corpus_language: lua
revision: 1
base: fc5d3a624f3c4b43a409bdb039d5ea16d8998412
base_files_sha256: 51a91ab347338a214b5a0d2892bdef43b86b32fd80753704594e7a71e3291ac0
cases_sha256: d3ec6b81645f9accd1c7e81cea194ea64f7135033c042ee9eb2ac69d5754ec64
owned: 52.lua
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/lua2/humaneval-52-lua.base/NOTICE.md
---
tier: flash
PATHS: 52.lua
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lua2 source=humaneval/52 kind=spec-impl

# below threshold (Lua)

## The task

Return True if all numbers in the list l are below threshold t.
>>> below_threshold([1, 2, 4, 10], 100)
True
>>> below_threshold([1, 20, 4, 10], 5)
False

## Interface

Return a module table in `52.lua` with the following functions. Call each as a plain function, with positional arguments in the order shown.

- `below_threshold(l: list<int>, t: int) -> bool` 

Use Lua 5.4 with 64-bit integers. Strings and map keys are UTF-8. Lists, tuples and sets are dense 1-based sequences; maps are string-keyed tables. An absent optional is nil at the call boundary. Inside a table, use `require("tests.fn_null")` as its absent-value sentinel. Return the value as a single result.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.lua) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/52` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
