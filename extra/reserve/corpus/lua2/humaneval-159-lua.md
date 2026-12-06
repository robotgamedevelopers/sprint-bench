---
family: corpus
slot: humaneval-159-lua
language: lua2
corpus_language: lua
revision: 1
base: 48f02de90f9adcaaa60075e323aa4e1a71a98f88
base_files_sha256: f390a6ba60584ac81df15575700e40a832e7bc9b9f688f8e9428a1989a76ec70
cases_sha256: ae514d6e30007a42e262b7b919ed441fbeba5c460a8faa7ab24b8ca9d8661efc
owned: 159.lua
licence: Apache-2.0 AND MIT
notice: extra/reserve/corpus/lua2/humaneval-159-lua.base/NOTICE.md
---
tier: flash
PATHS: 159.lua
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lua2 source=humaneval/159 kind=spec-impl

# eat (Lua)

## The task

You're a hungry rabbit, and you already have eaten a certain number of carrots,
but now you need to eat more carrots to complete the day's meals.
you should return an array of [ total number of eaten carrots after your meals,
                                the number of carrots left after your meals ]
if there are not enough remaining carrots, you will eat all remaining carrots, but will still be hungry.

Example:
* eat(5, 6, 10) -> [11, 4]
* eat(4, 8, 9) -> [12, 1]
* eat(1, 10, 10) -> [11, 0]
* eat(2, 11, 5) -> [7, 0]

Variables:
@number : integer
    the number of carrots that you have eaten.
@need : integer
    the number of carrots that you need to eat.
@remaining : integer
    the number of remaining carrots thet exist in stock

Constrain:
* 0 <= number <= 1000
* 0 <= need <= 1000
* 0 <= remaining <= 1000

Have fun :)

## Interface

Return a module table in `159.lua` with the following functions. Call each as a plain function, with positional arguments in the order shown.

- `eat(number: int, need: int, remaining: int) -> list<int>` 

Use Lua 5.4 with 64-bit integers. Strings and map keys are UTF-8. Lists, tuples and sets are dense 1-based sequences; maps are string-keyed tables. An absent optional is nil at the call boundary. Inside a table, use `require("tests.fn_null")` as its absent-value sentinel. Return the value as a single result.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.lua) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/159` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
