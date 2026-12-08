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

[Full card](../../extra/flash/corpus/lua2/humaneval-35-lua.md) · [Starter files](../../extra/flash/corpus/lua2/humaneval-35-lua.base/)
